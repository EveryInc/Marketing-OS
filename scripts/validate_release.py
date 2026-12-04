#!/usr/bin/env python3
"""Validate Git's release candidate; optionally build a portable skill ZIP.

Only indexed files plus nonignored additions are candidates. This deliberately does not
walk the checkout, so private notes, credentials and generated output cannot enter a ZIP.
Static checks are not a secrets audit or proof of agent behavior.
"""
import argparse
import os
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = {'.git', '.claude', '.private', '.env', '__pycache__', 'dist'}
# Repo-only tooling config: tracked so Claude Code loads the team's plugins here, never released.
REPO_ONLY = {Path('.claude/settings.json')}
SENSITIVE = re.compile(r'https://[^\s)]+\.slack\.com/archives/|/Users/[^\s/]+/|(?:xox[baprs]-)[A-Za-z0-9-]{10,}|github_pat_[A-Za-z0-9_]{20,}')
# The only files a host should list as skills: the front door and the four workflows.
PUBLIC_ENTRIES = {Path('SKILL.md')} | {Path(f'workflows/{w}/SKILL.md') for w in (
    'compound-strategy', 'compound-gtm', 'compound-copywriting', 'compound-art-direction')}
LINK = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
INLINE = re.compile(r'`([^`\n]+\.(?:md|json|yaml|yml|py))`')


def candidates(root):
    result = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=root, check=True, capture_output=True)
    return sorted({Path(p.decode()) for p in result.stdout.split(b'\0') if p} - REPO_ONLY)


def target_exists(root, source, target, files, inline=False):
    if any(c in target for c in '{}<>*'):
        return True  # Dynamic routing placeholders are reviewed manually.
    bases = [source.parent]
    if inline:
        bases.append(Path('.'))
        bases.extend(p for p in source.parents if p / 'SKILL.md' in files)
    for base in bases:
        resolved = (root / base / target).resolve()
        try:
            rel = resolved.relative_to(root.resolve())
        except ValueError:
            continue
        if rel in files and resolved.is_file():
            return True
    return False


def validate(root, paths):
    errors = []
    files = set(paths)
    if Path('SKILL.md') not in files:
        errors.append('Missing portable root SKILL.md')
    for rel in sorted(files):
        path = root / rel
        if any(part in PRIVATE for part in rel.parts) or path.is_symlink():
            errors.append(f'{rel}: private path or symlink in release')
            continue
        if not path.is_file():
            errors.append(f'{rel}: indexed file missing; stage its deletion before release')
            continue
        if path.suffix not in {'.md', '.json', '.yaml', '.yml'}:
            continue
        value = path.read_text(encoding='utf-8')
        if SENSITIVE.search(value):
            errors.append(f'{rel}: internal link, machine path, or possible credential requires review')
        if path.suffix == '.json':
            try:
                json.loads(value)
            except ValueError as exc:
                errors.append(f'{rel}: invalid JSON: {exc}')
        if path.name == 'SKILL.md' and rel not in PUBLIC_ENTRIES and re.match(r'\A---\n(?:.*\n)*?name:', value):
            errors.append(f'{rel}: only the five public entries may declare a skill name')
        if path.name == 'SKILL.md' and rel in PUBLIC_ENTRIES:
            front = re.match(r'\A---\n(.*?)\n---(?:\n|$)', value, re.S)
            if not front or not re.search(r'^name: [a-z0-9-]+\s*$', front[1], re.M) or not re.search(r'^description:\s*\S', front[1], re.M):
                errors.append(f'{rel}: missing or invalid skill name/description')
        if path.suffix != '.md':
            continue
        for raw in LINK.findall(value):
            target = unquote(raw.split(' "')[0].strip('<>').split('#')[0])
            if not target or re.match(r'[a-zA-Z][\w+.-]*:', target):
                continue
            if not target_exists(root, rel, target, files):
                errors.append(f'{rel}: broken packaged link {target}')
        for target in INLINE.findall(value):
            if '/' not in target or re.match(r'[a-zA-Z][\w+.-]*:', target) or ' ' in target:
                continue
            if not target_exists(root, rel, target, files, inline=True):
                errors.append(f'{rel}: unresolved packaged reference {target}')
    return errors


def load_terms(path):
    """Read a term list: one term per line; blank lines and lines starting with # are skipped."""
    return [t.strip() for t in Path(path).read_text(encoding='utf-8').splitlines()
            if t.strip() and not t.lstrip().startswith('#')]


PUBLIC_NAMES = ROOT / 'scripts' / 'public-names.txt'


def term_patterns(terms):
    """Match each term as written. A term of several words also matches its file-name form,
    such as 'pat-example' or 'pat_example' for 'Pat Example'."""
    patterns = []
    for t in terms:
        forms = [re.escape(t)]
        if ' ' in t:
            forms.append('[-_]'.join(re.escape(w) for w in t.lower().split()))
        patterns.append((t, re.compile(r'(?<![\w#])(?:' + '|'.join(forms) + r')(?![\w])')))
    return patterns


def strip_public(text, public):
    """Remove published people whose names share a word with a private term (Douglas Holt)."""
    for name in public:
        text = text.replace(name, ' ')
    return text


def private_term_hits(root, paths, terms, public=()):
    """Every release line that contains a private term. Used to prove the repo is clean."""
    patterns = term_patterns(terms)
    errors = []
    for rel in sorted(paths):
        path = root / rel
        if rel.suffix not in {'.md', '.json', '.yaml', '.yml', '.py', '.txt'} or not path.is_file():
            continue
        if rel == Path('scripts/public-names.txt'):
            continue
        for number, line in enumerate(path.read_text(encoding='utf-8', errors='ignore').splitlines(), 1):
            clean = strip_public(line, public)
            for term, pattern in patterns:
                if pattern.search(clean):
                    errors.append(f'{rel}:{number}: private term "{term}"')
    return errors


def private_term_errors(root, terms_path, base='origin/main', public=()):
    """Fail on private terms in lines added or changed since `base`.

    The term list stays outside the repository (for example in the operator's private
    profile). Only new or changed lines are checked, so older text can be cleaned up as
    files are touched. Use --all-files to check every line.
    """
    patterns = term_patterns(load_terms(terms_path))
    if not patterns:
        return []
    diff = subprocess.run(['git', '-C', str(root), 'diff', '--unified=0', base, '--', '.'],
                          capture_output=True, text=True, check=False).stdout
    errors, current = [], None
    for line in diff.splitlines():
        if line.startswith('+++ b/'):
            current = line[6:]
        elif line.startswith('+') and not line.startswith('+++') and current:
            if current == 'scripts/public-names.txt':
                continue
            clean = strip_public(line[1:], public)
            for term, pattern in patterns:
                if pattern.search(clean):
                    errors.append(f'{current}: private term "{term}" in an added line')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zip', type=Path, help='Write a complete every-marketing-os skill ZIP after validation')
    parser.add_argument('--private-terms', type=Path,
                        default=Path(os.environ['MARKETING_OS_PRIVATE_TERMS']) if os.environ.get('MARKETING_OS_PRIVATE_TERMS') else None,
                        help='A private list of names that must not enter the repository; checks lines added since origin/main')
    parser.add_argument('--all-files', action='store_true',
                        help='With --private-terms, check every line of every release file, not only changed lines')
    args = parser.parse_args()
    paths = candidates(ROOT)
    errors = validate(ROOT, paths)
    if args.private_terms:
        public = load_terms(PUBLIC_NAMES) if PUBLIC_NAMES.is_file() else []
        if args.all_files:
            errors += private_term_hits(ROOT, paths, load_terms(args.private_terms), public)
        else:
            errors += private_term_errors(ROOT, args.private_terms, public=public)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'PASS: {len(paths)} release files; JSON, skill metadata, local references, and privacy patterns checked.')
    if args.zip:
        args.zip.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.zip, 'w', zipfile.ZIP_DEFLATED) as archive:
            for path in paths:
                archive.write(ROOT / path, Path('every-marketing-os') / path)
        print(f'Package: {args.zip}')
    return 0


if __name__ == '__main__':
    sys.exit(main())

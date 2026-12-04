import json
import re
import tempfile
import unittest
from pathlib import Path
from validate_release import validate, candidates, ROOT, private_term_hits, load_terms, PUBLIC_NAMES


class ReleaseValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.files = []
        self.write('SKILL.md', '---\nname: example\ndescription: Example skill\n---\n')

    def write(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        self.files.append(Path(name))

    def errors(self):
        return validate(self.root, self.files)

    def test_valid_relative_link(self):
        self.write('references/a.md', '[entry](../SKILL.md)')
        self.assertEqual(self.errors(), [])

    def test_file_on_disk_but_not_in_package_fails(self):
        self.write('references/a.md', '[private](hidden.md)')
        (self.root / 'references/hidden.md').write_text('not packaged')
        self.assertTrue(any('broken packaged link' in e for e in self.errors()))

    def test_reference_outside_package_fails(self):
        self.write('references/a.md', '[outside](../../outside.md)')
        self.assertTrue(any('broken packaged link' in e for e in self.errors()))

    def test_symlink_rejected(self):
        (self.root / 'link.md').symlink_to(self.root / 'SKILL.md')
        self.files.append(Path('link.md'))
        self.assertTrue(any('symlink' in e for e in self.errors()))

    def test_private_file_rejected_even_if_indexed(self):
        self.write('.claude/settings.json', '{}')
        self.assertTrue(any('private path' in e for e in self.errors()))

    def test_internal_slack_url_rejected(self):
        self.write('notes.md', 'https://example.slack.com/archives/C123/p456')
        self.assertTrue(any('requires review' in e for e in self.errors()))

    def test_invalid_json_rejected(self):
        self.write('data.json', '{')
        self.assertTrue(any('invalid JSON' in e for e in self.errors()))

    def test_missing_entry_metadata_rejected(self):
        (self.root / 'SKILL.md').write_text('# Missing metadata')
        self.assertTrue(any('name/description' in e for e in self.errors()))

    def test_specialist_with_skill_name_rejected(self):
        self.write('craft/example/SKILL.md', '---\nname: example-two\ndescription: x\n---\n# Example\n')
        self.assertTrue(any('only the five public entries' in e for e in self.errors()))

    def test_repo_lists_five_skills_at_most(self):
        named = [p for p in candidates(ROOT) if p.name == 'SKILL.md'
                 and re.match(r'\A---\n(?:.*\n)*?name:', (ROOT / p).read_text(encoding='utf-8'))]
        self.assertLessEqual(len(named), 5, named)

    def test_plugin_lists_exactly_the_four_workflows(self):
        manifest = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
        workflows = ['compound-strategy', 'compound-gtm', 'compound-copywriting', 'compound-art-direction']
        self.assertEqual(manifest['skills'], [f'./workflows/{w}' for w in workflows])
        self.assertFalse((ROOT / 'skills').exists(), 'a skills/ folder would add more plugin skills')
        # A pinned version keeps every user on their cached copy until someone bumps it.
        # Without one, Claude Code uses the commit, so users get each change on update.
        self.assertNotIn('version', manifest, 'remove version from plugin.json, or bump it on every release')
        market = json.loads((ROOT / '.claude-plugin' / 'marketplace.json').read_text(encoding='utf-8'))
        self.assertEqual([p['name'] for p in market['plugins']], [manifest['name']])

    def test_plugin_workflows_do_the_front_doors_job(self):
        # A plugin install lists only the manifest's skills and never loads the root SKILL.md.
        # Each listed workflow must load the foundation's Start steps (the operator profile)
        # and say where repository paths resolve from, or that work is silently skipped.
        manifest = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
        for entry in manifest['skills']:
            text = (ROOT / entry / 'SKILL.md').read_text(encoding='utf-8')
            with self.subTest(workflow=entry):
                self.assertIn('../../foundation/marketing-os/SKILL.md', text)
                self.assertIn('follow its Start steps', text)
                self.assertRegex(text, r'MarketingOS folder two levels above this file')

    def test_every_skill_file_reachable_from_the_front_door(self):
        files = set(candidates(ROOT))
        pattern = re.compile(r'\]\(([^)#\s]+)|`([A-Za-z0-9_./-]+)`')

        def refs(path):
            found = set()
            for a, b in pattern.findall((ROOT / path).read_text(encoding='utf-8', errors='ignore')):
                target = a or b
                bases = [path.parent, Path('.')] + [q for q in path.parents if q / 'SKILL.md' in files]
                for base in bases:
                    for cand in (base / target, base / target / 'SKILL.md'):
                        try:
                            rel = (ROOT / cand).resolve().relative_to(ROOT.resolve())
                        except ValueError:
                            continue
                        if rel in files and rel.suffix == '.md':
                            found.add(rel)
            return found

        seen, todo = {Path('SKILL.md')}, [Path('SKILL.md')]
        while todo:
            for ref in refs(todo.pop()):
                if ref not in seen:
                    seen.add(ref)
                    todo.append(ref)
        missing = sorted(str(p) for p in files if p.name == 'SKILL.md' and p not in seen)
        self.assertEqual(missing, [])

    def test_routing_cases_name_existing_paths(self):
        import json
        cases = json.loads((ROOT / 'workflows/evals/routing-cases.json').read_text())['cases']
        for case in cases:
            for line in case['expected']:
                for path in re.findall(r'[a-z-]+/[a-z0-9_./-]+', line):
                    path = path.rstrip('.')
                    self.assertTrue((ROOT / path).exists() or (ROOT / path / 'SKILL.md').exists(),
                                    f"{case['id']}: {path}")

    def test_specialist_prose_without_frontmatter_supported(self):
        self.write('craft/example/SKILL.md', '# Routed reference')
        self.assertEqual(self.errors(), [])

    def test_owning_skill_reference_resolves(self):
        self.write('craft/example/SKILL.md', '# Routed reference')
        self.write('craft/example/references/one.md', '`references/two.md`')
        self.write('craft/example/references/two.md', '# Second reference')
        self.assertEqual(self.errors(), [])


    def test_listed_private_name_fails(self):
        self.write('craft/example/SKILL.md', '# Example\nAsk Pat Example before sending.\n')
        hits = private_term_hits(self.root, self.files, ['Pat Example'])
        self.assertEqual(hits, ['craft/example/SKILL.md:2: private term "Pat Example"'])

    def test_published_person_with_shared_name_passes(self):
        self.write('references/canon.md', 'Pat Holt on cultural branding.\n')
        self.assertEqual(private_term_hits(self.root, self.files, ['Pat'], ['Pat Holt']), [])
        self.write('references/other.md', 'Pat approves the brief.\n')
        self.assertEqual(len(private_term_hits(self.root, self.files, ['Pat'], ['Pat Holt'])), 1)

    def test_file_name_form_of_a_private_name_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'a.md').write_text('See cases/pat-example-brief.md.\nThen pat_example.json.\n', encoding='utf-8')
            hits = private_term_hits(root, [Path('a.md')], ['Pat Example'])
            self.assertEqual(len(hits), 2, hits)

    def test_channel_terms_match_with_their_hash(self):
        self.write('notes.md', 'Post it in #growth today.\n')
        self.assertEqual(len(private_term_hits(self.root, self.files, ['#growth'])), 1)

    def test_repo_has_no_name_from_private_list(self):
        """Runs only where the operator's private list is set (MARKETING_OS_PRIVATE_TERMS)."""
        import os
        terms_path = os.environ.get('MARKETING_OS_PRIVATE_TERMS')
        if not terms_path:
            self.skipTest('MARKETING_OS_PRIVATE_TERMS is not set')
        # Worked examples and test fixtures still name people until the owner decides
        # whether they ship. Every other release file must be clean.
        held = ('docs/cases/', 'docs/plans/', '/evals/fixtures/', '/evals/runs/',
                'strategy/compound-marketing/evals/cases.json',
                'strategy/compound-marketing/tests/test_check_run.py')
        paths = [p for p in candidates(ROOT) if not any(h in '/' + p.as_posix() for h in held)]
        hits = private_term_hits(ROOT, paths, load_terms(terms_path), load_terms(PUBLIC_NAMES))
        self.assertEqual(hits, [], '\n'.join(hits[:20]))

    def test_repo_claude_settings_never_released(self):
        self.assertNotIn(Path('.claude/settings.json'), candidates(ROOT))


if __name__ == '__main__':
    unittest.main()

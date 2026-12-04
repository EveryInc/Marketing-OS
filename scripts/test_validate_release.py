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

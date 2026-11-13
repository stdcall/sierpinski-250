"""Problems and solutions in the sources: the label of a solution is `sol:` +
the slug of its (first) problem, the solutions follow the order of their
problems, every problem has at most one solution, and in the final stage
exactly one; the problems count 1–250. In the draft a solution may name a
problem not typed yet."""
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from lint_typst import CODE, call_end, scan  # noqa: E402


def chapter_files():
    """The chapter files in the order of content/main.typ."""
    main = (ROOT / 'content/main.typ').read_text()
    return [ROOT / 'content' / name for name in
            re.findall(r'(?m)^\s*#?include "([0-9]{2}-[^"]+\.typ)"', main)]


def objects():
    """(problem labels in order, [(solution label, problem labels)])."""
    problems, solutions = [], []
    for path in chapter_files():
        text = path.read_text()
        kinds, _ = scan(text)
        for m in re.finditer(r'#(problem|solution)(?![\w-])', text):
            if kinds[m.start()] != CODE:
                continue
            i = call_end(text, kinds, m.end())
            call = text[m.start():i]
            label = re.match(r'\s*<([\w:.-]+)>', text[i:])
            label = label.group(1) if label else None
            if m.group(1) == 'problem':
                problems.append(label)
            else:
                # The problems are named in the parentheses (a joint
                # solution) or else in the first content block; the
                # parentheses may also hold options.
                head = re.match(r'#solution(?:\(([^)]*)\))?(?:\[([^\]]*)\])?',
                                call)
                named = re.findall(r'@(pr:[\w-]+)', head.group(1) or '')
                if not named:
                    named = re.findall(r'@(pr:[\w-]+)', head.group(2) or '')
                solutions.append((label, named))
    return problems, solutions


class Problems(unittest.TestCase):
    def test_labels_order_and_coverage(self):
        problems, solutions = objects()
        self.assertTrue(problems, 'No problems in the sources')
        self.assertNotIn(None, problems)
        self.assertLessEqual(len(problems), 250)
        self.assertEqual(len(problems), len(set(problems)))
        final = json.loads(
            (ROOT / 'config/project.json').read_text()).get('stage') == 'final'
        named = []
        for label, refs in solutions:
            with self.subTest(solution=label):
                self.assertTrue(refs, 'A solution names its problem')
                self.assertEqual(label, 'sol:' + refs[0][3:],
                                 'The label of a solution is sol: + the '
                                 'slug of its first problem')
                # In the draft a solution may be typed before its problem.
                for ref in refs:
                    if final:
                        self.assertIn(ref, problems)
                named += [ref for ref in refs if ref in problems]
        self.assertEqual(len(named), len(set(named)),
                         'A problem has one solution')
        self.assertEqual(named, sorted(named, key=problems.index),
                         'Solutions follow the order of their problems')
        if final:
            self.assertEqual(len(problems), 250)
            self.assertEqual(set(named), set(problems))


if __name__ == '__main__':
    unittest.main()

"""Spacing rules of the style, measured in a compiled PDF."""
from pathlib import Path
import subprocess
import tempfile
import unittest

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
HEAD = '''#import "/content/book-style.typ": book-style
#import "/content/main-defs.typ": *
#import "/content/statements.typ": *
#show: book-style
'''


def lines(source):
    """The text lines of the first page: (baseline, characters)."""
    with tempfile.TemporaryDirectory(prefix='sierpinski-layout-',
                                     dir='/tmp') as directory:
        pdf = Path(directory) / 'layout.pdf'
        result = subprocess.run([
            'typst', 'compile', '--root', str(ROOT),
            '--font-path', str(ROOT / 'assets/fonts'),
            '--ignore-system-fonts', '-', str(pdf),
        ], input=HEAD + source, text=True, capture_output=True)
        assert result.returncode == 0 and result.stderr == '', result.stderr
        with pymupdf.open(pdf) as document:
            found = []
            for block in document[0].get_text('rawdict')['blocks']:
                for line in block.get('lines', []):
                    chars = [c for s in line['spans'] for c in s['chars']]
                    if chars:
                        found.append((max(c['origin'][1] for c in chars),
                                      chars))
            return found


def text(chars):
    return ''.join(c['c'] for c in chars)


class Layout(unittest.TestCase):
    def test_section_heading_space(self):
        # A section heading stands at the same distance after a paragraph,
        # a display and a remark: the weak space of a remark does not take
        # the place of the heading's own.
        found = lines('''
#unnumbered-chapter(listed: false)[Решения]
#solution-section[Первый]
#solution[@pr:a][Текст.] <sol:a>
#solution-section[Второй]
#solution[@pr:b][Текст. #remark[Примечание петитом.]] <sol:b>
#solution-section[Третий]
#solution[@pr:c][Текст: $ x = y. $] <sol:c>
#solution-section[Четвертый]
#solution[@pr:d][Текст.] <sol:d>
#pagebreak()
#problem[Задача.] <pr:a>
#problem[Задача.] <pr:b>
#problem[Задача.] <pr:c>
#problem[Задача.] <pr:d>
''')
        gaps = [base - found[index - 1][0]
                for index, (base, chars) in enumerate(found)
                if text(chars).startswith(('II.', 'III.', 'IV.'))]
        self.assertEqual(len(gaps), 3)
        self.assertAlmostEqual(min(gaps), max(gaps), delta=0.01, msg=gaps)

    def test_spaced_word_space(self):
        # A word space at an edge of a letterspaced run is wider than the
        # space between its letters by the tracking (a plain space is only a
        # little wider, and a tight line shrinks it below); a comma follows
        # the last letter closely; no edge mark is printed.
        found = lines('''
Смотри #spaced[Френкель] и #spaced[Alford], далее.
''')
        chars = [c for _, line in found for c in line]
        self.assertNotIn('⁣', ''.join(c['c'] for c in chars))

        def gap(before, after):
            index = next(i for i, c in enumerate(chars)
                         if c['c'] == before
                         and chars[i + 1:] and any(
                             d['c'] == after for d in chars[i + 1:i + 4]))
            following = next(d for d in chars[index + 1:]
                             if d['c'] == after)
            return following['origin'][0] - chars[index]['origin'][0] \
                - (chars[index]['bbox'][2] - chars[index]['bbox'][0])

        letters = gap('Ф', 'р')
        self.assertGreater(gap('ь', 'и'), 1.5 * letters)
        self.assertGreater(gap('и', 'Ф'), 1.5 * letters)
        self.assertLess(gap('d', ','), 0.5 * letters)


if __name__ == '__main__':
    unittest.main()

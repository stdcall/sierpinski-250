"""The name index: built from the marks, sorted as Russian, page runs."""
from pathlib import Path
import subprocess
import tempfile
import unittest

import pymupdf

ROOT = Path(__file__).resolve().parents[2]

SOURCE = '''#import "/content/book-style.typ": book-style
#import "/content/main-defs.typ": *
#import "/content/index-style.typ": name-index
#show: book-style
#nm("Эйлер (Euler L.)")Эйлер и #nm("Мёбиус (Moebius A. F.)")Мёбиус.
#pagebreak()
#nm("Эйлер (Euler L.)")Эйлер, #nm("Менее (Mene X.)")Менее.
#pagebreak()
#nm("Эйлер (Euler L.)")Эйлер, снова #nm("Эйлер (Euler L.)")Эйлер.
#pagebreak()
#nm("Абель (Abel N. H.)")Абель, #nm("Мёбиус (Moebius A. F.)")Мёбиус.
#pagebreak()
#nm("Мёбиус (Moebius A. F.)")Мёбиус.
#pagebreak()
#name-index
'''


class NameIndex(unittest.TestCase):
    def test_entries_pages_and_links(self):
        with tempfile.TemporaryDirectory(prefix='sierpinski-index-',
                                         dir='/tmp') as directory:
            pdf = Path(directory) / 'index.pdf'
            result = subprocess.run([
                'typst', 'compile', '--root', str(ROOT),
                '--font-path', str(ROOT / 'assets/fonts'),
                '--ignore-system-fonts', '-', str(pdf),
            ], input=SOURCE, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, '')
            with pymupdf.open(pdf) as document:
                page = document[-1]
                text = page.get_text()
                lines = [' '.join(line.split()) for line in
                         text.replace('⁠', '').splitlines()
                         if line.strip()]
                links = [link for link in page.get_links() if 'page' in link]
        # The initials are bound to one another and to the name by
        # non-breaking spaces; the strings of the marks are not changed.
        self.assertIn('Abel\xa0N.\xa0H.)', text)
        self.assertIn('Moebius\xa0A.\xa0F.)', text)
        self.assertIn('Euler\xa0L.)', text)
        # Russian order with «ё» as «е»; three pages in a row as a range,
        # two neighbouring pages listed; one page number per page even with
        # two marks on it.
        self.assertEqual(lines[:4], [
            'Абель (Abel N. H.) 4',
            'Мёбиус (Moebius A. F.) 1, 4, 5',
            'Менее (Mene X.) 2',
            'Эйлер (Euler L.) 1—3',
        ])
        # Every page number is a link: 1 + 1 + 3 + 2 (both ends of 1—3).
        self.assertEqual(len(links), 7)
        self.assertEqual(sorted(link['page'] for link in links),
                         [0, 0, 1, 2, 3, 3, 4])


if __name__ == '__main__':
    unittest.main()

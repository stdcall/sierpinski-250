"""Compile the shared styles and inspect the actual numbered records."""
import json
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
COMMON = ['--root', str(ROOT), '--font-path', str(ROOT / 'assets/fonts'),
          '--ignore-system-fonts']


def records(source):
    result = subprocess.run(
        ['typst', 'eval', *COMMON,
         'query(metadata).map(it => if type(it.value) == dictionary '
         '{ (..it.value, at: it.location().position()) } else { it.value })',
         '--in', '-', '--format', 'json'],
        input=source, capture_output=True, text=True, cwd=ROOT)
    assert result.returncode == 0 and result.stderr == '', result.stderr
    return [r for r in json.loads(result.stdout) if isinstance(r, dict)]


HEAD = '''#import "/content/book-style.typ": book-style
#import "/content/main-defs.typ": *
#import "/content/statements.typ": *
#show: book-style
'''


class Numbering(unittest.TestCase):
    def test_problems_solutions_formulas(self):
        # Problems count through the book across sections; a solution has
        # the number of its problem; formulas restart at each problem and
        # solution; sections are numbered I, II within their part.
        found = records(HEAD + '''
#unnumbered-chapter(listed: false)[Задачи] <ch:problems>
#problem-section[Первый] <sec:first>
#problem[Задача. $ a = a $ <eq:first-one> $ b = b $ <eq:first-two>]
<pr:first>
#problem(star: true)[Задача.] <pr:second>
#problem-section[Второй] <sec:second>
#problem[Задача. $ c = c $ <eq:third-one>] <pr:third>
#unnumbered-chapter(listed: false)[Решения] <ch:solutions>
#solution-section[Первый] <sec:first-solutions>
#solution([@pr:first], [@pr:second])[Решение. $ d = d $ <eq:joint>]
<sol:first>
#solution-section[Второй] <sec:second-solutions>
#solution[@pr:third][Решение.] <sol:third>
Ссылки: @pr:second, @sol:third, @eq:first-two, @sec:second,
@sec:second-solutions.
''')
        numbered = [(r['family'], r['number']) for r in found
                    if r.get('kind') == 'numbered']
        self.assertEqual([n for f, n in numbered if f == 'pr'],
                         [[1], [2], [3]])
        self.assertEqual([n for f, n in numbered if f == 'sol'], [[1], [3]])
        self.assertEqual([n for f, n in numbered if f == 'eq'],
                         [[1], [2], [1], [1]])
        self.assertEqual([n for f, n in numbered if f == 'heading'
                          and n is not None], [[1], [2], [1], [2]])
        stars = [r.get('star') for r in found
                 if r.get('kind') == 'numbered' and r['family'] == 'pr']
        self.assertEqual(stars, [False, True, False])
        refs = [r for r in found if r.get('kind') == 'cross-reference']
        self.assertEqual([r['printed'] for r in refs],
                         ['2', '3', '2', 'II', 'II'])
        self.assertTrue(all(r['resolved'] for r in refs))
        # Each problem leads to its solution (the joint one for 1 and 2),
        # each number of a solution back to its problem.
        links = [r for r in found if r.get('kind') == 'solution-link']
        heads = {r['number']: r['target-position'] for r in links
                 if r['from'] == 'problem'}
        self.assertTrue(all(heads.values()))
        self.assertEqual(heads[1], heads[2])
        self.assertEqual(sorted(r['number'] for r in links
                                if r['from'] == 'solution'), [1, 2, 3])

    def test_endnotes_and_statements(self):
        # A note takes the page of the first reference outside the notes;
        # theorems and lemmas count separately, corollaries restart at each
        # theorem; the appendix restarts the formulas.
        found = records(HEAD + '''
Ссылка @trn:second и @trn:first.
#pagebreak()
Ещё ссылка @trn:first.
#unnumbered-chapter[Примечания] <ch:notes>
#endnote[Первое. $ e = e $ <eq:note>] <trn:first>
#endnote[Второе, см. @trn:first.] <trn:second>
#unnumbered-chapter(face: "corner")[Приложение] <ch:appendix>
#article(author: [В.~Серпинский])[Статья] <sec:article>
#theorem[Теорема. $ f = f $ <eq:theorem>] <th:first>
#corollary[Следствие.] <cor:first>
#corollary[Следствие.] <cor:second>
#lemma[Лемма.] <lem:first>
#theorem(title: [Чебышева])[Теорема.] <th:second>
#corollary[Следствие.] <cor:third>
#lemma(numbered: false)[Лемма.]
#proof(head: [Доказательство формулы @eq:theorem.])[Текст.]
''')
        numbered = [(r['family'], r['number'][-1]) for r in found
                    if r.get('kind') == 'numbered' and r.get('number')]
        self.assertEqual([n for f, n in numbered if f == 'trn'], [1, 2])
        self.assertEqual([n for f, n in numbered if f == 'th'], [1, 2])
        self.assertEqual([n for f, n in numbered if f == 'lem'], [1])
        self.assertEqual([n for f, n in numbered if f == 'cor'], [1, 2, 1])
        self.assertEqual([n for f, n in numbered if f == 'eq'], [1, 1])
        places = [r for r in found if r.get('kind') == 'endnote-reference']
        self.assertEqual([(r['number'], r['in-note']) for r in places],
                         [(2, False), (1, False), (1, False), (1, True)])
        heads = {r['number']: r['target-position'] for r in found
                 if r.get('kind') == 'endnote-link'}
        self.assertEqual(heads[1]['page'], 1)
        self.assertEqual(heads[2]['page'], 1)
        refs = [r['printed'] for r in found
                if r.get('kind') == 'cross-reference']
        self.assertEqual(refs, ['2', '1', '1', '1', '1'])

    def test_page_references_and_helpers(self):
        # A page reference prints the page of its target: a labelled object
        # or a place marked <pg:…>; the other helpers of the text compile.
        found = records(HEAD + '''
#unnumbered-chapter[Очерк] <ch:essay>
Текст#note[Сноска.] и#tr-note[Сноска переводчика.] и#ed-note[Редакция.]
и#editor-note[Сноска редактора.], и в формуле $ x = y#note[В формуле.] $
#diploma[Совет университета сим объявляет.]
После диплома, место<pg:after-diploma>.
#signature[И.~Мельников]
#pagebreak()
#problem[Задача.] <pr:only>
См. стр.~#page-number[@pr:only] и стр.~#page-number[@pg:after-diploma],
также @pg:after-diploma.
''')
        refs = [r['printed'] for r in found
                if r.get('kind') == 'cross-reference']
        self.assertEqual(refs, ['2', '1', '1'])

    def test_footnotes_count_through_a_part(self):
        # The footnotes (#note, #tr-note, #editor-note) count through a part
        # of the book across its pages and restart at the next part; the
        # editorial notes «*1)» do not take a number. Every mark is printed
        # with a parenthesis, «1)», like «*1)».
        source = HEAD + '''
#unnumbered-chapter[Очерк] <ch:essay>
Один#note[Первая.], два#tr-note[Вторая.].
#pagebreak()
Три#editor-note[Третья.], ред.#ed-note[Редакция.], четыре#note[Четвёртая.].
#unnumbered-chapter[Предисловие] <ch:preface>
Снова#note[Первая части.].
'''
        result = subprocess.run(
            ['typst', 'eval', *COMMON,
             'query(footnote).map(f => (f.location().page(), '
             'counter(footnote).at(f.location()).first(), '
             'numbering(f.numbering, ..counter(footnote).at(f.location()))))',
             '--in', '-', '--format', 'json'],
            input=source, capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        found = json.loads(result.stdout)
        numbers = [n for _, n, _ in found]
        # The editorial note is counted and then given back (its own «*1)»).
        self.assertEqual([n for i, n in enumerate(numbers) if i != 3],
                         [1, 2, 3, 4, 1])
        self.assertEqual([mark for _, _, mark in found],
                         ['1)', '2)', '3)', '*1)', '4)', '1)'])


if __name__ == '__main__':
    unittest.main()

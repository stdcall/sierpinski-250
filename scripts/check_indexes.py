"""Check the marks of the name index, `#nm("Дирихле (Dirichlet P. G. L.)")`.

A mark is `metadata((kind: "name-mark", entry: "…"))`: the entry exactly as
the index prints it. The pages come from where the marks stand, so there is
nothing to compare with the printed index; what remains is what free-text
marks get wrong on their own: one person under two spellings splits an entry
into two that sort next to each other.
"""
from collections import defaultdict
import re


def marks(metadata):
    for item in metadata:
        value = item.get('value', item)
        if isinstance(value, dict) and value.get('kind') == 'name-mark':
            yield value, item.get('position') or value.get('position')


def spelling_key(entry):
    """The entry without case, «ё», spacing and punctuation."""
    key = entry.casefold().replace('ё', 'е')
    return ' '.join(re.sub(r'[.,()\-]', ' ', key).split())


def surname(entry):
    return entry.split('(')[0].split()[0] if entry.split() else entry


def index_checks(metadata, *, final=True):
    """Errors and warnings of the marks; an empty index is an error only in
    the finished book."""
    errors, warnings = [], []
    spellings = defaultdict(set)
    surnames = defaultdict(set)
    count = 0
    for value, position in marks(metadata):
        where = f' (PDF page {position["page"]})' if position else ''
        entry = value.get('entry')
        if not isinstance(entry, str) or not entry.strip():
            errors.append('a name mark carries no entry' + where)
            continue
        count += 1
        if entry != entry.strip() or re.search(r'\s{2,}', entry):
            errors.append(f'name entry {entry!r} has stray whitespace' + where)
        if entry.count('(') != entry.count(')'):
            errors.append(f'name entry {entry!r} has unbalanced parentheses'
                          + where)
        spellings[spelling_key(entry)].add(entry)
        surnames[surname(entry).casefold().replace('ё', 'е')].add(entry)
    if not count:
        (errors if final else warnings).append(
            'the name index is empty: no #nm marks in the text')
    for forms in spellings.values():
        if len(forms) > 1:
            errors.append('one name entry spelled several ways (the marks of '
                          'one entry use one string): '
                          + ' / '.join(sorted(forms)))
    for forms in surnames.values():
        if len(forms) > 1 and len({spelling_key(f) for f in forms}) > 1:
            warnings.append('one surname under several entries (different '
                            'people, as «Лебег А.», «Лебег В.»?): '
                            + ' / '.join(sorted(forms)))
    return errors, warnings

"""Content for /notes/ pages rendered by tools/render_notes.py.

Each module in tools/notes/ defines PAGES (a list of page dicts). Bodies are
markdown-lite: blank line = paragraph, "- " lines = list, "> " = aside note,
[text](url) links ((h:slug) = /hotels/slug.html), **bold**, *italic*.
"""
import glob, importlib.util, os

PAGES = []
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notes', '*.py'))):
    _spec = importlib.util.spec_from_file_location('notes_' + os.path.basename(_f)[:-3], _f)
    _m = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_m)
    PAGES += _m.PAGES

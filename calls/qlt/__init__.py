from calls.qlt.editor import QuiltEditor
from calls.utils import is_within_sys

def qlt(args):
    filename = args[0] if args else None

    if filename and not is_within_sys(filename):
        print(f"qlt: {filename}: Permission denied")
        return

    editor = QuiltEditor(filename)
    editor.run()

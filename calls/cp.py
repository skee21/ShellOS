import os
import shutil
from calls.utils import is_within_sys

def cp(args):
    if len(args) < 2:
        print("cp: missing destination operand")
        return

    recursive = False
    paths = args
    if "-r" in args:
        recursive = True
        paths = [p for p in args if p != "-r"]

    if len(paths) < 2:
        print("cp: missing destination operand")
        return

    src = paths[0]
    dest = paths[1]

    if not is_within_sys(src):
        print(f"cp: {src}: Permission denied")
        return
    if not is_within_sys(dest):
        print(f"cp: {dest}: Permission denied")
        return

    try:
        if os.path.isdir(src):
            if recursive:
                shutil.copytree(src, dest)
            else:
                print(f"cp: -r not specified; omitting directory '{src}'")
        else:
            shutil.copy2(src, dest)
    except FileNotFoundError:
        print(f"cp: cannot copy '{src}': No such file or directory")
    except FileExistsError:
        print(f"cp: cannot copy to '{dest}': File exists")
    except Exception as e:
        print(f"cp: {e}")

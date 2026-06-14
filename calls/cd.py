import os
from calls.utils import get_sys_path, is_within_sys

def cd(args):
    if not args:
        try:
            os.chdir(get_sys_path())
        except Exception as e:
            print(f"cd: error: {e}")
        return
        
    target_path = args[0]
    if not is_within_sys(target_path):
        print(f"cd: {target_path}: Permission denied")
        return

    try:
        os.chdir(target_path)
    except FileNotFoundError:
        print(f"cd: {target_path}: No such file or directory")
    except NotADirectoryError:
        print(f"cd: {target_path}: Not a directory")
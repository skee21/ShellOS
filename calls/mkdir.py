import os
from calls.utils import is_within_sys

def mkdir(args):
    if not args:
        print("mkdir: missing operand")
        return
    
    for path in args:
        if not is_within_sys(path):
            print(f"mkdir: {path}: Permission denied")
            continue
        try:
            os.mkdir(path)
        except FileExistsError:
            print(f"mkdir: cannot create directory '{path}': File exists")
        except FileNotFoundError:
            print(f"mkdir: cannot create directory '{path}': No such file or directory")
        except Exception as e:
            print(f"mkdir: {e}")

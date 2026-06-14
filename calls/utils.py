import os

def get_sys_path():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "sys"))

def is_within_sys(path):
    sys_path = get_sys_path()
    abs_path = os.path.abspath(path)
    try:
        common = os.path.commonpath([sys_path, abs_path])
        return common == sys_path
    except ValueError:
        return False

def get_relative_cwd():
    sys_path = get_sys_path()
    cwd = os.path.abspath(os.getcwd())
    try:
        rel = os.path.relpath(cwd, sys_path)
    except ValueError:
        return "?"
    if rel == ".":
        return "~"
    return "~/" + rel.replace("\\", "/")

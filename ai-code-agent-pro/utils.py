import difflib

def diff(a,b):
    return "\n".join(difflib.unified_diff(a.splitlines(), b.splitlines()))

"""Schema comparison helpers."""


def diff_schemas(old, new):
    removed = [c for c in old if c not in new]
    added = [c for c in new if c not in old]
    return {"removed": removed, "added": added}

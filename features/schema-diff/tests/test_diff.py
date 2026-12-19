from impl.diff import diff_schemas


def test_diff_reports_added_and_removed():
    assert diff_schemas(["a", "b"], ["b", "c"]) == {"removed": ["a"], "added": ["c"]}

from prism.parsing.python_ast import PythonAstParser


def keys(source: str) -> list[str]:
    parsed = PythonAstParser().parse("settings.py", source.encode(), "settings", False)
    assert not parsed.parse_error
    return [read.key for read in parsed.module_env_reads]


def test_assignment_only_reads_rhs() -> None:
    actual = keys('os.environ["OUTPUT"] = os.environ["INPUT"]')
    assert actual == ["INPUT"]


def test_deletion_is_not_a_read() -> None:
    actual = keys('from os import environ\ndel environ["TEMP"]')
    assert actual == []


def test_augmented_assignment_reads_current_value() -> None:
    actual = keys('os.environ["PATH"] += ":extra"')
    assert actual == ["PATH"]


def test_lookup_is_a_read() -> None:
    actual = keys('value = os.environ["HOME"]')
    assert actual == ["HOME"]

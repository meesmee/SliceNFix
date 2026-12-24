from sliceNfix.analyzer import analyze
# Tests for the AST analyzer, using the example program in examples/.

from sliceNfix.analyzer import analyze

PATH = "examples/buggytrial1.py"   # change to your example file's exact name


def test_assignment_reads_and_writes():
    info, _ = analyze(PATH)
    assert "scores" in info[31]["writes"]
    assert info[31]["reads"] == {"groups", "c"}


def test_append_counts_as_write():
    info, _ = analyze(PATH)
    assert "result" in info[15]["writes"]


def test_parameters_are_writes():
    info, _ = analyze(PATH)
    assert "scores" in info[24]["writes"]


def test_control_dependence():
    _, control = analyze(PATH)
    assert control[15] == 14
    assert control[14] == 13
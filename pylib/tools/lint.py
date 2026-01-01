"""Dependency-free lint for pylib.

Every Python file must compile and follow a handful of style rules. No
third-party linter, so the CI job needs nothing but a Python interpreter.
"""
import pathlib
import sys

MAX_LINE = 100
ROOT = pathlib.Path(__file__).resolve().parent.parent


def check(path):
    problems = []
    name = path.relative_to(ROOT).as_posix()
    source = path.read_text(encoding="utf-8")
    try:
        compile(source, name, "exec")
    except SyntaxError as error:
        problems.append("%s:%s: syntax error: %s" % (name, error.lineno, error.msg))
    if source and not source.endswith("\n"):
        problems.append("%s: no newline at end of file" % name)
    for number, line in enumerate(source.splitlines(), 1):
        if "\t" in line:
            problems.append("%s:%d: tab character" % (name, number))
        if line != line.rstrip():
            problems.append("%s:%d: trailing whitespace" % (name, number))
        if len(line) > MAX_LINE:
            problems.append("%s:%d: line longer than %d characters" % (name, number, MAX_LINE))
    return problems


def main():
    files = sorted(p for p in ROOT.rglob("*.py") if "__pycache__" not in p.parts)
    problems = []
    for path in files:
        problems.extend(check(path))
    for problem in problems:
        print(problem)
    if problems:
        print("lint failed: %d problem(s) in %d file(s)" % (len(problems), len(files)))
        return 1
    print("lint ok: %d file(s)" % len(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())

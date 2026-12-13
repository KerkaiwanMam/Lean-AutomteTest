"""Workbook 5.4 — find calls to keywords that do not exist, including inside TRY/EXCEPT,
where `robot --dryrun` does not look.

Usage (from tests/robot, inside the venv):
    python solutions/workbook/tools/check_keyword_calls.py exercises/L5_dryrun_hole.robot
    python solutions/workbook/tools/check_keyword_calls.py solutions/workbook            # a whole folder

Exit code 0 = every call resolved, 1 = at least one unknown keyword (use it as a pre-commit gate).

How it works: robot.api.parsing reads each file; the script follows Resource imports, collects the
user keywords they define, asks libdoc for the keyword names of every imported library (BuiltIn always),
then checks every keyword call — in tests, keywords, setups/teardowns, templates and every block.
A Resource path in a variable is followed when ${CURDIR}, ${/} and the file's own *** Variables ***
defaults resolve it (Workbook 6.6 parity.robot); a path only the command line sets is reported and skipped.
Not checked (by design, say so in the report): names held in a variable (Run Keyword ${name}) — guard those
with `Keyword Should Exist` — names passed as arguments to your own keywords, and keywords of libraries
that fail to load.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

from robot.api.parsing import ModelVisitor, get_model, get_resource_model
from robot.libdocpkg import LibraryDocumentation

RUN_KEYWORD_WRAPPERS = {  # BuiltIn keywords whose FIRST argument is another keyword name
    "runkeyword", "runkeywordandignoreerror", "runkeywordandreturnstatus", "runkeywordandexpecterror",
    "runkeywordandcontinueonfailure", "runkeywordif", "runkeywordunless", "waituntilkeywordsucceeds",
    "repeatkeyword", "runkeywordandwarnonfailure",
}
SKIP_ARGS_BEFORE_NAME = {"runkeywordandexpecterror": 1, "waituntilkeywordsucceeds": 2, "repeatkeyword": 1}


def norm(name: str) -> str:
    return re.sub(r"[\s_]", "", name).lower()


def embedded_pattern(name: str) -> re.Pattern | None:
    if "${" not in name:
        return None
    parts = re.split(r"\$\{[^}]+\}", name)
    return re.compile("^" + "(.+?)".join(re.escape(p) for p in parts) + "$", re.IGNORECASE)


class Collector(ModelVisitor):
    def __init__(self):
        self.defined: list[str] = []
        self.calls: list[tuple[str, int]] = []
        self.resources: list[str] = []
        self.libraries: list[str] = []
        self.variables: dict[str, str] = {}

    def visit_Keyword(self, node):
        self.defined.append(node.name)
        self.generic_visit(node)

    def visit_KeywordCall(self, node):
        self._call(node.keyword, node.args, node.lineno)

    def _call(self, name, args, lineno):
        if not name:
            return
        self.calls.append((name, lineno))
        key = norm(name.split(".")[-1])
        if key in RUN_KEYWORD_WRAPPERS:
            skip = SKIP_ARGS_BEFORE_NAME.get(key, 0)
            if len(args) > skip:
                self.calls.append((args[skip], lineno))

    def _fixture(self, node):
        if node.name and node.name.upper() != "NONE":
            self._call(node.name, node.args, node.lineno)

    visit_Setup = visit_Teardown = visit_SuiteSetup = visit_SuiteTeardown = _fixture
    visit_TestSetup = visit_TestTeardown = _fixture

    def visit_TestTemplate(self, node):
        if node.value:
            self.calls.append((node.value, node.lineno))

    def visit_Template(self, node):
        if node.value:
            self.calls.append((node.value, node.lineno))

    def visit_Variable(self, node):
        # Only one-value scalars from the *** Variables *** section: enough to follow
        # "Resource    ${LEGACY}" where ${LEGACY} is built from ${CURDIR} and ${/}
        if node.name and node.name.startswith("${") and len(node.value) == 1:
            self.variables[node.name[2:-1].lower()] = node.value[0]

    def visit_ResourceImport(self, node):
        self.resources.append(node.name)

    def visit_LibraryImport(self, node):
        self.libraries.append(node.name)


def parse(path: Path) -> Collector:
    model = get_resource_model(path) if path.suffix == ".resource" else get_model(path)
    c = Collector()
    c.visit(model)
    return c


def library_keywords(name: str, base: Path, cache: dict) -> set[str]:
    target = str((base / name).resolve()) if name.endswith(".py") else name
    if target not in cache:
        try:
            cache[target] = {norm(k.name) for k in LibraryDocumentation(target).keywords}
        except Exception as error:  # a library that cannot load is reported, not guessed
            print(f"  ! cannot load library {name}: {error}")
            cache[target] = set()
    return cache[target]


def resolve_import_path(value: str, current: Path, variables: dict[str, str]) -> str | None:
    """Replaces ${CURDIR}, ${/} and the file's own scalar variables (default values only).

    Returns None when a variable is still left, e.g. one that only the command line sets.
    A --variable given at run time can point the import elsewhere: this checks the DEFAULT target.
    """
    builtins = {"curdir": str(current.parent), "/": os.sep}
    for _ in range(10):  # variables may refer to each other; 10 levels is plenty
        names = re.findall(r"\$\{([^}]+)\}", value)
        if not names:
            return value
        for name in names:
            key = name.lower()
            if key in builtins:
                value = value.replace("${" + name + "}", builtins[key])
            elif key in variables:
                value = value.replace("${" + name + "}", variables[key])
            else:
                return None
    return None


def check_file(path: Path, lib_cache: dict) -> list[str]:
    defined_exact: set[str] = set()
    embedded: list[re.Pattern] = []
    libs: set[str] = set(library_keywords("BuiltIn", path.parent, lib_cache))
    lib_names: set[str] = {"builtin"}
    seen: set[Path] = set()
    todo = [path]
    while todo:  # follow Resource imports transitively
        current = todo.pop()
        if current in seen or not current.exists():
            continue
        seen.add(current)
        c = parse(current)
        for k in c.defined:
            pat = embedded_pattern(k)
            if pat:
                embedded.append(pat)
            else:
                defined_exact.add(norm(k))
        for lib in c.libraries:
            libs |= library_keywords(lib, current.parent, lib_cache)
            lib_names.add(norm(Path(lib).stem))
        for res in c.resources:
            target = resolve_import_path(res, current, c.variables) if "${" in res else res
            if target is None:
                print(f"  ! {current}: cannot follow 'Resource {res}' (path set only at run time) — its keywords are not checked")
                continue
            todo.append((current.parent / target).resolve())
    problems = []
    for name, line in parse(path).calls:
        if "${" in name or "@{" in name:
            continue  # name in a variable: guard it with Keyword Should Exist
        owner, _, short = name.rpartition(".")
        key = norm(short if owner and norm(Path(owner).stem) in lib_names | {norm(Path(p).stem) for p in map(str, seen)} else name)
        if key in defined_exact or key in libs or any(p.match(short or name) for p in embedded):
            continue
        problems.append(f"{path}:{line}: unknown keyword '{name}'")
    return problems


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    files: list[Path] = []
    for arg in argv:
        p = Path(arg)
        files += sorted(p.rglob("*.robot")) + sorted(p.rglob("*.resource")) if p.is_dir() else [p]
    cache: dict = {}
    problems = [msg for f in files for msg in check_file(f.resolve(), cache)]
    for msg in problems:
        print(msg)
    print(f"{len(files)} file(s) checked · {len(problems)} unknown keyword call(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

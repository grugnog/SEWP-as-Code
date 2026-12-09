"""Policy text quoted in the Catala modules must match the canonical files in sources/ (SC-001).

Each paragraph under a ``#### Source: <citation> — `sources/<path>` `` heading must appear in
that file after markup and whitespace are stripped. Every citation code the engine can emit must be emitted by a
rule block in a section that quotes its source.
"""

import html
import re
from pathlib import Path

import pytest

from sewp_compliance import load_engine

ROOT = Path(__file__).parents[2]
MODULES = sorted((ROOT / "src/catala").glob("*.catala_en.md"))
SOURCE_HEADING = re.compile(r"^#### Source: .* — `(sources/[^`]+)`\s*$")


def normalize(text: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = re.sub(r"(?m)^\s*>+", " ", text)
    text = text.replace("**", "").replace("|", " ")
    # Tag boundaries in the XML/HTML sources add or drop spaces, so compare without whitespace.
    return re.sub(r"\s+", "", text)


def quotes() -> list[tuple[str, str, str]]:
    """(module:line, source path, paragraph) for every quoted paragraph."""
    found = []
    for module in MODULES:
        source, para, start = None, [], 0
        lines = module.read_text().splitlines() + ["#"]
        for n, line in enumerate(lines, 1):
            if line.startswith("#") or line.startswith("```") or not line.strip():
                if source and para:
                    found.append((f"{module.name}:{start}", source, " ".join(para)))
                para = []
                if line.startswith("#") or line.startswith("```"):
                    match = SOURCE_HEADING.match(line)
                    source = match.group(1) if match else None
                continue
            if source:
                if not para:
                    start = n
                para.append(line)
    return found


QUOTES = quotes()


@pytest.fixture(scope="module")
def source_text():
    cache = {}

    def get(path):
        if path not in cache:
            cache[path] = normalize((ROOT / path).read_text())
        return cache[path]

    return get


def test_quotes_found():
    assert len(QUOTES) >= 40


@pytest.mark.parametrize(("where", "path", "para"), QUOTES, ids=[q[0] for q in QUOTES])
def test_quote_is_verbatim(source_text, where, path, para):
    assert (ROOT / path).is_file(), f"{where}: {path} missing"
    assert normalize(para) in source_text(path), f"{where}: not verbatim in {path}"


def test_every_citation_is_emitted_under_a_quoted_source():
    variants = set(load_engine().types.PolicyCitationCode.Code.__members__)
    covered = set()
    for module in MODULES:
        quoted, in_code = False, False
        for line in module.read_text().splitlines():
            if line.startswith("```"):
                in_code = not in_code
            elif in_code:
                if quoted:
                    covered.update(re.findall(r"PolicyCitationCode\.(\w+)", line))
            elif line.startswith("#"):
                if SOURCE_HEADING.match(line):
                    quoted = True
                elif not line.startswith("####"):
                    quoted = False
    assert variants - covered == set()

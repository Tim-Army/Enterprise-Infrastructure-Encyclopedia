#!/usr/bin/env python3
"""Keep the memos embedded in the Approved Scoping Memo Builder page in step with their sources.

Usage: sync_scoping_memo.py [--check]

publishing/interactive/scoping-memo/ holds one YAML record for each product
(fortiswitch.yaml, fortianalyzer.yaml, fortimanager.yaml, and
forticlient-ems.yaml) and the lab diagram that the record names (an SVG file, or
a PNG file when there is no SVG). The page
publishing/interactive/approved-scoping-memo.html carries a copy of each record
and each diagram, so that it works as a single file with no server.

Without --check the copies in the page are rewritten. This needs PyYAML.

With --check the script prints a message and exits with status 1 if a copy is
out of date, which validate.sh uses. The check needs only the standard
library. Without PyYAML it says that a copy is out of date and does not name a
mistake inside a record; with PyYAML it names the mistake and its place. It
compares:

- the SHA-256 hash of each source file with the hash that the page states;
- the SHA-256 hash of the memo data in the page with the hash that the script
  stored beside it, so a change made by hand in the page is found;
- each diagram in the page with its file;
- the list of records in the folder with the list in the page.

When PyYAML is installed, the check also builds the data again from the
sources and compares all of it with the page. Only this last comparison finds
a page that an older version of this script wrote.

The script reads a record by the rules of the page: a value is text, except an
empty value and a plain whole number. So 7.0, 0830, 22:00, yes, and 2026-10-29
stay as they are written. A record holds text and whole numbers only, each key
once, and no YAML tags, anchors, and aliases.

The page mends some mistakes in a file that a reader opens, and says so in a
note. The script does not mend a record that it publishes. It stops and names
the place of each of these:

- a list item written as Label: text with no quotation marks, in a block list
  or in a list in brackets, where the page would read the item as text;
- a key with no value, or an empty list item;
- a YAML tag, such as !!str or !!int, because a record needs none and the page
  does not read every tag in every place;
- a YAML anchor or alias (the signs & and *), because a record needs none and
  the page reads none;
- a %TAG directive, the line before a document that gives tags a short name,
  because a record has no tags and the page cannot read every such line (a
  %YAML line passes);
- a record of more than 2,000,000 bytes, counted with CRLF line ends, because
  Open a file of the page takes no larger file;
- a record with more than 50 levels of lists and mappings, one inside the
  other, because Open a file of the page takes no such file;
- one of the characters U+0085, U+2028, and U+2029 written as it is, because
  PyYAML takes each of them for a line end and the page takes it for text
  (written as an escape in quotation marks, both read it alike);
- a byte order mark, the character U+FEFF, after the first character of the
  file, because it cannot be seen, and because the page reads a second mark
  at the start of a file as no character while PyYAML reads it as the first
  character of the first key (one mark at the very start passes, and so does
  the character written as an escape in quotation marks);
- a key of digits only in a mapping with other keys, because a browser orders
  such keys by their value and puts them before the other keys (a key with a
  zero in front, as 007, and a number from 4294967295 on in quotation marks
  keep their places, so they pass);
- half of a character that is written as two backslash-u escapes;
- a text in quotation marks that runs over a line end, when a space or a tab
  stands after the last word of a line, or when an empty line follows a
  backslash at a line end, because the page reads other text there than YAML
  gives;
- inside brackets or braces: a key with a question mark right before it,
  because the page reads the question mark as a part of the key; a hyphen
  with no quotation marks that stands alone as an item or as a value; and a
  text with no quotation marks that goes on in a line that is not indented
  more than the block around the brackets (at the top of a record, where no
  block stands around them: less than the line on which they open). The page
  cannot read a file with the second or the third;
- a block text whose sign (| or >) stands on a line after its key or its
  hyphen and is not indented more than that key or hyphen, because PyYAML
  takes the text as the value all the same, and the page cannot read the
  file;
- more than one line with the end mark of a document (three dots), and line
  ends with two carriage returns, because the page does not read such a file
  as YAML does;
- three hyphens at the start of a record with no space, tab, or line end after
  them, as in ---title: text, because the page takes them there for the start
  mark of a document, whatever follows, and YAML takes them for the first
  characters of a text;
- a record with no section, which the page does not take for a memo;
- a record whose file name holds anything but letters, digits, dot, underscore,
  and hyphen, or whose name is custom, which the page uses for a memo that a
  reader opens from a file, or __proto__, under which a browser cannot keep a
  reader's changes.

The rules about a text in quotation marks over a line end and about two
carriage returns are simple on purpose. The script also stops where the page
would read the same text as YAML: at such a space, tab, or empty line when
only the closing quotation mark follows, and at two carriage returns between
two keys.

The memos of the page are templates, by the rules of their owner, and the
script holds each record to these rules, which the page does not ask of a
file that a reader opens:

- the letters draft stand nowhere, in no letter case, in a key or in a value,
  also not inside a longer word, and also not with a character between them
  that cannot be seen (a format character of Unicode, such as a soft hyphen
  or a zero width space). A letter of another alphabet that looks the same
  is not found;
- the same letters stand nowhere in the text of an SVG lab diagram. The
  script reads that file as text, with its character references resolved,
  and it leaves out a picture that the file holds as a data address in
  base64. Letters that stand in two elements side by side are not found,
  and a PNG diagram is a picture, which the script does not read;
- the status is empty, and the header has no key status;
- the header holds [Memo ID] as the memo ID, with no version number, and one
  date of the calendar written as YYYY-MM-DD;
- the revision history has one row, with the version 0.1 and the date of the
  header. A change to a template is not an update of a memo, so it adds no
  row and no version number;
- each key that these rules read stands in lower case, and no key beside it
  differs from it only in letter case: title, status, note, header, and
  revision_history at the top, memo_id_version and date in the header, and
  version and date in the row.

These rules read the keys by their names. A status word under a key of
another name, or a second table of revisions under another name, is not
found: the page prints every key of a record, and the script does not know
what a key means that it does not read.

To add a product: put its YAML record and its diagram in the folder, add its
name to ORDER below if it must have a fixed place, then run the script
without --check. The record must have the same top-level keys as the others:
title, status, note, header, revision_history, and the sections, and it must
keep the rules for a template above.
"""

from __future__ import annotations

import argparse
import base64
import datetime
import hashlib
import html
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SOURCES = os.path.join(ROOT, "publishing", "interactive", "scoping-memo")
PAGE = os.path.join(ROOT, "publishing", "interactive", "approved-scoping-memo.html")
# The block of the page that holds the data. Both kinds of line end are accepted, because Git for Windows
# can check the page out with CRLF.
BLOCK = re.compile(
    r'(<!-- BEGIN memo-presets:[^\r\n]*-->\r?\n<script id="memo-presets" type="application/json">)(.*?)(</script>\r?\n<!-- END memo-presets -->)',
    re.S,
)
TEST_CONFIGURATION = ("assessment_method_evidence_and_test_configuration", "test_configuration")
# The order of the memos on the page. The first one opens when the reader has made no choice: the FortiSwitch
# memo, which is the model for the others. A record that is not listed comes after these, by name.
ORDER = ["fortiswitch", "fortianalyzer", "fortimanager", "forticlient-ems"]
# Files that a record names and that were never in the repository. The page tells the reader that such a file
# is not on the page. The FortiSwitch memo names an SVG file of its diagram.
KNOWN_MISSING = {"Approved-Scoping-Memo-FortiSwitch-Lab-Diagram.svg"}
# The page reads a record with these rules (see fromYaml in the page), and so does this script.
WHOLE_NUMBER = r"^(?:0|-?[1-9][0-9]*)\Z"
MAX_SAFE_INTEGER = 2**53 - 1  # larger whole numbers stay text in the page, because JavaScript cannot hold them
TRAILING_SPACE = re.compile(r"[\t\n\v\f\r \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]+\Z")  # the white space of JavaScript, which the page strips
DIAGRAM_NAME = re.compile(r"([A-Za-z0-9._-]+)\.(png|svg|jpe?g)\b", re.I)
SAFE_NAME = re.compile(r"^[A-Za-z0-9._-]+\Z")
# Names that a record cannot have, and why.
RESERVED_IDS = {
    "custom": "the page uses the name custom for a memo that a reader opens from a file",
    "__proto__": "a browser cannot keep a reader's changes to a memo with the name __proto__",
}
# A key of digits only. A JavaScript object lists such keys first, whatever their place in the record.
DIGIT_KEY = re.compile(r"^(?:0|[1-9][0-9]*)\Z")
MAX_INDEX_KEY = 4294967295
# Three characters that PyYAML takes for line ends, by the rules of YAML 1.1, and that the page takes for text.
ODD_LINE_END = re.compile("[\u0085\u2028\u2029]")
ODD_LINE_END_NAMES = {"\u0085": "next line", "\u2028": "line separator", "\u2029": "paragraph separator"}
# One byte order mark at the start of a file is no character for PyYAML and for the page. A browser takes one mark
# away when it reads a file and the YAML reader of the page takes away one more, so the page reads a second mark at
# the start as no character too, and PyYAML reads it as the first character of the first key.
BYTE_ORDER_MARK = chr(0xFEFF)
# Where a document starts, the reader of the page takes three hyphens for the start mark, whatever follows them.
# YAML takes them for the mark only before a space, a tab, or a line end, and before anything else for the first
# characters of a text.
GLUED_MARK = re.compile(r"---[^ \t]")
# Open a file of the page takes no file above this size (MAX_YAML_BYTES in the page). The largest record has about
# 60,000 bytes.
MAX_RECORD_BYTES = 2000000
# Open a file of the page takes no file with more levels of lists and mappings, one inside the other, than this
# (MAX_LEVELS in the page). The top of a record is level 1. The records have six levels.
MAX_LEVELS = 50
# The rules of the owner for a template: see the docstring.
DRAFT = re.compile("draft", re.I)
# A picture inside an SVG file is one long text of letters and digits, in which the five letters can stand by chance.
DATA_ADDRESS = re.compile(r"data:[a-z0-9.+/-]*;base64,[a-z0-9+/=\s]*", re.I)
MEMO_ID = "[Memo ID]"
FIRST_VERSION = "0.1"
ONE_DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")
YAML_TAG = "tag:yaml.org,2002:"
# The top-level keys of a record that are not sections (META in the page).
NOT_SECTIONS = ("title", "status", "note", "header", "revision_history")
# The keys that the rules for a template read in the header and in the row of the revision history.
HEADER_RULE_KEYS = ("memo_id_version", "date")
ROW_RULE_KEYS = ("version", "date")
BACKSLASH = chr(92)
LINE_END = re.compile(r"\r\n|\r|\n")
# In a text in quotation marks: an empty line after a backslash at a line end. PyYAML and the page read it in
# different ways.
EMPTY_LINE_AFTER = re.compile(r"(?:\r\n|\r|\n)[ \t]*(?=[\r\n])")
BIG_ESCAPE = re.compile(re.escape(BACKSLASH) + "U([0-9A-Fa-f]{8})")
HIGH_HALF, LOW_HALF = (0xD800, 0xDBFF), (0xDC00, 0xDFFF)


class FlowMap(dict):
    """A mapping that the record writes in braces, as {a: b, c: d}."""


def is_record(name: str) -> bool:
    return name.lower().endswith((".yaml", ".yml"))


def name_problem(name: str) -> str | None:
    """What is wrong with the file name of a record, if anything. The page uses the name without its ending as an ID."""
    if not SAFE_NAME.match(name):
        return f"{name!r}: the name of a record may hold only letters, digits, dot, underscore, and hyphen. Give the file another name."
    if os.path.splitext(name)[0] in RESERVED_IDS:
        return f"{name}: {RESERVED_IDS[os.path.splitext(name)[0]]}. Give the file another name."
    return None


def join_halves(text: str) -> str:
    """Two backslash-u escapes that make one character become that character, as in the page."""
    if not any(0xD800 <= ord(c) <= 0xDFFF for c in text):
        return text
    out = []
    index = 0
    while index < len(text):
        first = ord(text[index])
        if HIGH_HALF[0] <= first <= HIGH_HALF[1] and index + 1 < len(text) and LOW_HALF[0] <= ord(text[index + 1]) <= LOW_HALF[1]:
            out.append(chr(0x10000 + ((first - 0xD800) << 10) + (ord(text[index + 1]) - 0xDC00)))
            index += 2
        else:
            out.append(text[index])
            index += 1
    return "".join(out)


def has_half(text: str) -> bool:
    return any(0xD800 <= ord(c) <= 0xDFFF for c in text)


def line_of(text: str, at: int) -> int:
    """The number of the line that holds the place at. CR LF, a lone carriage return, and LF each end one line, as
    in an editor and in the page. The text has LF for each CR LF of the file, so a line end with two carriage
    returns, which a record must not have, counts once here, as PyYAML reads it. The page reads it as two."""
    return sum(1 for _ in LINE_END.finditer(text, 0, at)) + 1


def glued_start(text: str) -> int | None:
    """The place of three hyphens at the start of a record that have no space, tab, or line end after them, or None.
    Before the first line of a record, PyYAML and the page pass over one byte order mark, empty lines, comment
    lines, and directive lines alike, so the test looks at the first line after those. A line with a tab in it is
    not counted as empty here: PyYAML cannot read it."""
    at = 1 if text.startswith(BYTE_ORDER_MARK) else 0
    while at < len(text):
        end = LINE_END.search(text, at)
        line = text[at : end.start() if end else len(text)]
        rest = line.lstrip(" ")
        if rest and not rest.startswith("#") and not line.startswith("%"):
            return at if GLUED_MARK.match(line) else None
        if end is None:
            break
        at = end.end()
    return None


def too_deep(name: str) -> str:
    """The message for a record with too many levels. It is the same when the count finds them and when the YAML
    reader runs out of room first, which it does from about 330 levels on."""
    return (
        f"{name}: the record has more than {MAX_LEVELS} levels of lists and mappings, one inside the other, "
        "and Open a file of the page takes no such file. A memo record has far fewer levels."
    )


def seen_letters(text: str) -> str:
    """The text without its format characters (the Unicode category Cf, such as a soft hyphen and a zero width
    space), which a reader does not see between two letters."""
    return "".join(c for c in text if unicodedata.category(c) != "Cf")


def real_date(text) -> bool:
    """Is this one date of the calendar, written as YYYY-MM-DD?"""
    if not isinstance(text, str) or not ONE_DATE.match(text):
        return False
    try:
        datetime.date(int(text[:4]), int(text[5:7]), int(text[8:]))
    except ValueError:
        return False
    return True


def shown(key) -> str:
    """A key as a message names it. A key that is empty, or that holds a line end or another character that
    cannot be printed, is written in quotation marks with escapes, so that a message stays on one line."""
    text = str(key)
    return text if text and text.isprintable() else repr(text)


def relative(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def read_bytes(name: str) -> bytes:
    with open(os.path.join(SOURCES, name), "rb") as handle:
        data = handle.read()
    # Text files are hashed with LF line ends, so a checkout with CRLF gives the same hash.
    return data if name.lower().endswith(".png") else data.replace(b"\r\n", b"\n")


def file_hash(name: str) -> str:
    return hashlib.sha256(read_bytes(name)).hexdigest()


def folder() -> list[str]:
    return sorted(os.listdir(SOURCES))


def yaml_files() -> list[str]:
    return [n for n in folder() if is_record(n)]


def data_hash(presets) -> str:
    """The hash of the memo data as the page carries it. It is stored beside the data."""
    text = json.dumps(presets, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8", "surrogatepass")).hexdigest()


def memo_loader():
    """A YAML loader that reads a record as the page does."""
    import yaml  # PyYAML

    class RecordRule(yaml.YAMLError):
        """Valid YAML that a record does not hold. at: the place in the text, when it is not the place of the mark."""

        def __init__(self, problem, mark, at=None):
            super().__init__(problem)
            self.problem, self.problem_mark, self.rule = problem, mark, True
            self.line = None if at is None else line_of(mark.buffer, at)

    def quoted_lines(event):
        """A text in quotation marks that runs over a line end. YAML drops the white space before the line end, and
        the page keeps it. YAML reads an empty line after a backslash at a line end as a line end, and the page does
        not. Both forms are refused, so that a record reads the same in both."""
        start, end = event.start_mark, event.end_mark
        if start is None or end is None or start.buffer is None or start.line == end.line:
            return
        raw, at, last = start.buffer, start.pointer + 1, end.pointer - 1
        double = event.style == '"'
        content = True  # something stands before this place in the line: at first, the quotation mark
        while at < last:
            char = raw[at]
            if double and char == BACKSLASH:
                if raw[at + 1] not in "\r\n":
                    content = True  # an escape, also the one for a space, is text
                    at += 2
                    continue
                if EMPTY_LINE_AFTER.match(raw, at + 1, last):
                    raise RecordRule(
                        "a text in quotation marks has a backslash at a line end and an empty line after it. "
                        "YAML reads the empty line as a line end, and the page does not. Take the empty line out, or write the line end as backslash-n",
                        start,
                        at,
                    )
                content = False
                at = LINE_END.match(raw, at + 1).end()
            elif char in " \t":
                stop = at
                while raw[stop] in " \t":
                    stop += 1
                if content and raw[stop] in "\r\n":
                    raise RecordRule(
                        "a text in quotation marks runs over a line end, and a space or a tab stands at the end of the line. "
                        "YAML drops it, and the page keeps it as text. Take it out",
                        start,
                        at,
                    )
                at = stop
            else:
                content = char not in "\r\n"
                at += 1

    def plain_lines(event, need):
        """A text with no quotation marks inside brackets or braces that runs over a line end. The page ends the text
        at a line that is indented less than the block around the brackets allows, and then it cannot read the file."""
        start, end = event.start_mark, event.end_mark
        if start is None or end is None or start.buffer is None or start.line == end.line:
            return
        raw = start.buffer
        for found in LINE_END.finditer(raw, start.pointer, end.pointer):
            at = found.end()
            indent = 0
            while raw[at + indent] == " ":
                indent += 1
            rest = at + indent
            while raw[rest] in " \t":
                rest += 1
            if indent < need and raw[rest] not in "\r\n":
                raise RecordRule(
                    "a text with no quotation marks inside brackets or braces goes on in a line that is indented too little, "
                    f"and the page cannot read the file then. Indent the line by {need} or more spaces, or put the text on one "
                    "line. If the text ends on the line before, a bracket or a brace is not closed there: close it",
                    start,
                    rest,
                )

    def block_sign(event, parent):
        """A block text whose sign (| or >) stands on a line after its key or its hyphen, at the column of that key or
        hyphen or to the left of it. PyYAML takes the text that follows as the value. The page takes a value on a line
        of its own only when that line is indented more, and then it cannot read the file."""
        mark = event.start_mark
        around = parent.start_mark if parent is not None else None
        if mark is None or around is None or mark.column > around.column:
            return
        raise RecordRule(
            "the sign of a block text (| or >) stands on a line of its own and is not indented more than the key or the "
            "hyphen that it belongs to. YAML takes the text as the value all the same, and the page cannot read the file "
            "then. Put the sign on the line of the key or the hyphen, or indent it more",
            mark,
        )

    def lone_hyphen(event):
        """A hyphen with no quotation marks that stands alone inside brackets or braces, right before a comma, a
        bracket, or a brace. YAML reads it as the text of one hyphen. The page reads no text there, and then it cannot
        read the file. A hyphen that is a key, as in {-: text}, reads the same in both."""
        mark = event.start_mark
        if event.value != "-" or mark is None or mark.buffer is None:
            return
        after = mark.buffer[mark.pointer + 1 : mark.pointer + 2]
        if after and after in ",[]{}":
            raise RecordRule(
                "a hyphen with no quotation marks stands alone inside brackets or braces. YAML reads it as text, and the "
                "page cannot read the file then. Put the hyphen in quotation marks",
                mark,
            )

    def line_indent(mark):
        """The number of spaces at the start of the line of a mark."""
        if mark is None or mark.buffer is None:
            return 0
        start = mark.pointer - mark.column
        indent = 0
        while mark.buffer[start + indent : start + indent + 1] == " ":
            indent += 1
        return indent

    class MemoLoader(yaml.SafeLoader):
        flow_need = None  # inside brackets or braces: the indentation that the page asks of a line on which a text goes on

        def compose_node(self, parent, index):
            # A record has no tag, no anchor, and no alias. The page reads a tag or an anchor in some places only, and
            # a tag that does not fit its value would stop PyYAML with an error that names no place. When a value has
            # an anchor and a tag, the message is about the one that stands first, because the mark is its place.
            event = self.peek_event()
            mark = event.start_mark
            tag = getattr(event, "tag", None)
            alias = isinstance(event, yaml.AliasEvent)
            anchor = alias or getattr(event, "anchor", None) is not None
            tag_first = tag is not None and mark is not None and mark.buffer is not None and mark.buffer[mark.pointer : mark.pointer + 1] == "!"
            if anchor and not tag_first:
                sign, word = ("*", "alias") if alias else ("&", "anchor")
                raise RecordRule(
                    f"the record holds a YAML {word} (the sign {sign} before a name), and a record has no anchors and no aliases. "
                    f"Write a repeated part out in full, and put a text that starts with {sign} in quotation marks",
                    mark,
                )
            if tag is not None:
                name = "!!" + tag[len(YAML_TAG) :] if tag.startswith(YAML_TAG) else tag
                raise RecordRule(
                    f"the record holds the YAML tag {shown(name)}, and a record has no tags. "
                    "Take the tag out, and put a value that must stay text in quotation marks",
                    mark,
                )
            if isinstance(event, yaml.ScalarEvent):
                if event.style in ("'", '"'):
                    quoted_lines(event)
                elif event.style in ("|", ">"):
                    block_sign(event, parent)
                elif event.style is None and self.flow_need is not None:
                    lone_hyphen(event)
                    plain_lines(event, self.flow_need)
            opened = self.flow_need is None and getattr(event, "flow_style", None) is True
            if opened:
                # The page reads what stands in brackets or braces by the indentation of the block around them: a
                # text that goes on in the next line must be indented more than that block. At the top of the
                # document no block stands around them, and the page takes the indentation of the line on which they
                # open.
                block = parent.start_mark if parent is not None else None
                self.flow_need = block.column + 1 if block is not None else line_indent(mark)
            try:
                return super().compose_node(parent, index)
            finally:
                if opened:
                    self.flow_need = None

        def construct_mapping(self, node, deep=False):
            seen = set()
            for key_node, _ in node.value:
                mark = key_node.start_mark
                if (
                    getattr(node, "flow_style", False)
                    and mark is not None
                    and mark.buffer is not None
                    and mark.pointer > 0
                    and mark.buffer[mark.pointer - 1] == "?"
                ):
                    raise RecordRule(
                        "a key inside brackets or braces has a question mark right before it. YAML reads the question mark as a "
                        "sign, and the page reads it as a part of the key. Put the key in quotation marks",
                        mark,
                    )
                key = self.construct_object(key_node, deep=True)
                try:
                    twice = key in seen
                    seen.add(key)
                except TypeError:  # a key that is a list or a mapping: the loader reports it
                    continue
                if twice:
                    raise yaml.constructor.ConstructorError(
                        "while reading a mapping", node.start_mark, f"the key {key!r} is there twice", key_node.start_mark
                    )
            return super().construct_mapping(node, deep=deep)

    def whole_number(loader, node):
        text = loader.construct_scalar(node)
        if not re.match(WHOLE_NUMBER, text):
            # The rule above lets only a plain whole number come here. This is a second guard.
            raise yaml.constructor.ConstructorError(
                None, None, f"the value {text!r} has the tag !!int and is not a plain whole number", node.start_mark
            )
        if len(text) > 17:
            # Above MAX_SAFE_INTEGER in any case. Python does not make a number from more than 4,300 digits.
            return text
        value = int(text)
        return value if abs(value) <= MAX_SAFE_INTEGER else text

    def text_value(loader, node):
        return join_halves(loader.construct_scalar(node))

    def mapping(loader, node):
        # A pair in a list in brackets, as in [Label: text], is a mapping in flow style with no braces. The page takes
        # only a mapping that starts with a brace for a mapping in braces, and so does this script.
        mark = node.start_mark
        braces = bool(getattr(node, "flow_style", False)) and (
            mark is None or mark.buffer is None or mark.buffer[mark.pointer : mark.pointer + 1] == "{"
        )
        data = FlowMap() if braces else {}
        yield data
        data.update(loader.construct_mapping(node))

    # Only an empty value and a plain whole number are not text.
    MemoLoader.yaml_implicit_resolvers = {}
    MemoLoader.add_implicit_resolver("tag:yaml.org,2002:null", re.compile(r"^(?:~|null|Null|NULL|)$"), ["~", "n", "N", ""])
    MemoLoader.add_implicit_resolver("tag:yaml.org,2002:int", re.compile(WHOLE_NUMBER), list("-0123456789"))
    MemoLoader.add_constructor("tag:yaml.org,2002:int", whole_number)
    MemoLoader.add_constructor("tag:yaml.org,2002:str", text_value)
    MemoLoader.add_constructor("tag:yaml.org,2002:map", mapping)
    return yaml, MemoLoader


def deeper(value, levels: int) -> bool:
    """Is the value nested more than this many levels of lists and mappings? The count uses no recursion, as the
    count of the page does, so the answer is the same on every computer."""
    todo = [(value, 1)]
    seen: dict[int, int] = {}
    while todo:
        item, level = todo.pop()
        if not isinstance(item, (dict, list)) or seen.get(id(item), 0) >= level:
            continue
        if level > levels:
            return True
        seen[id(item)] = level
        todo.extend((child, level + 1) for child in (item.values() if isinstance(item, dict) else item))
    return False


def tidy(value):
    """Text as the page keeps it: LF line ends, and no space at the end."""
    if isinstance(value, dict):
        return {key: tidy(item) for key, item in value.items()}
    if isinstance(value, list):
        return [tidy(item) for item in value]
    if isinstance(value, str):
        return TRAILING_SPACE.sub("", value.replace("\r\n", "\n").replace("\r", "\n"))
    return value


def check_values(value, where: str, problems: list[str]) -> None:
    """A memo holds text and whole numbers only. Anything else is a mistake in the YAML."""
    if isinstance(value, dict):
        for key, item in value.items():
            # A key of digits below 2 to the power 32 minus 1. The length is tested first: Python does not make a
            # number from more than 4,300 digits.
            digits = (isinstance(key, int) and not isinstance(key, bool) and 0 <= key < MAX_INDEX_KEY) or (
                isinstance(key, str) and DIGIT_KEY.match(key) is not None and len(key) < 11 and int(key) < MAX_INDEX_KEY
            )
            if digits and len(value) > 1:
                # The rule is strict on purpose: it holds also where the keys of digits already stand first and in
                # rising order, so that a record never depends on the order that a browser gives its keys.
                problems.append(
                    f"{where}: the key {key} is a number. A browser orders keys of digits by their value and puts them "
                    f"before the other keys of a mapping, so a record has no such key beside other keys. "
                    f"Add a letter to it, for example FY{key}."
                )
            elif not isinstance(key, str):
                problems.append(f"{where}: the key {key!r} is not text. Put it in quotation marks.")
            elif has_half(key):
                problems.append(f"{where}: a key holds half of a character that is written as two backslash-u escapes. Write the character itself.")
            if item is None:
                problems.append(
                    f'{where}.{shown(key)}: the key has no value. For an empty text write "". '
                    "If a comma split the text before this key, put that text in quotation marks."
                )
            else:
                check_values(item, f"{where}.{shown(key)}", problems)
    elif isinstance(value, list):
        # The rule of the page (fromYaml): an item written as Label: text, with no braces, is meant as text when the
        # list also holds text, or when every item of the list is such an item and no two of them have the same label.
        def plain(item) -> bool:
            return item is None or not isinstance(item, (dict, list))

        singles = [
            item
            for item in value
            if isinstance(item, dict) and not isinstance(item, FlowMap) and len(item) == 1 and plain(next(iter(item.values())))
        ]
        texts = sum(1 for item in value if plain(item))
        labels = {repr(next(iter(item))) for item in singles}
        as_text = bool(singles) and (texts > 0 or (len(singles) == len(value) and len(singles) > 1 and len(labels) == len(singles)))
        for index, item in enumerate(value):
            place = f"{where}[{index + 1}]"
            if item is None:
                problems.append(f'{place}: the item is empty. For an empty text write "".')
            elif as_text and any(item is one for one in singles):
                problems.append(
                    f"{place}: an item written as Label: text is read as a mapping, and the page would print it as text. "
                    "Put the item in quotation marks."
                )
            else:
                check_values(item, place, problems)
    elif isinstance(value, bool) or not isinstance(value, (str, int)):
        problems.append(f"{where}: the value {value!r} is not text. Put it in quotation marks.")
    elif isinstance(value, str) and has_half(value):
        problems.append(f"{where}: the text holds half of a character that is written as two backslash-u escapes. Write the character itself.")


def template_rules(memo: dict, name: str, problems: list[str]) -> None:
    """The rules of the owner for the memos of the page, which are templates: the letters draft nowhere, no status
    word, [Memo ID] and one date in the header, one row in the revision history, with the version 0.1 and that date,
    and each key that these rules read in lower case only."""

    def no_draft(value, where: str) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                if isinstance(key, str) and DRAFT.search(seen_letters(key)):
                    problems.append(
                        f"{where}: the key {shown(key)} holds the letters draft. A memo of the page is a template, and "
                        "it names no draft, also not inside a longer word. Use another word."
                    )
                no_draft(item, f"{where}.{shown(key)}")
        elif isinstance(value, list):
            for index, item in enumerate(value):
                no_draft(item, f"{where}[{index + 1}]")
        elif isinstance(value, str) and DRAFT.search(seen_letters(value)):
            problems.append(
                f"{where}: the text holds the letters draft. A memo of the page is a template, and it names no draft, "
                "also not inside a longer word. Use another word."
            )

    def one_form(mapping: dict, where: str, names: tuple[str, ...]) -> None:
        # The page prints a key in another letter case too, beside the key that the rules read.
        for key in mapping:
            form = key.lower() if isinstance(key, str) else None
            if form in names and key != form:
                problems.append(
                    f"{where}: the key {shown(key)} differs from the key {form} only in its letter case. The rules for a "
                    f"template read the key {form}, and a record has no other key of that name. Write it as {form}, or take it out."
                )

    no_draft(memo, name)
    one_form(memo, name, NOT_SECTIONS)
    status = memo.get("status")
    if status is not None and str(status).strip():
        problems.append(f'{name}.status: a memo of the page is a template, and it has no status word. Write status: "".')
    header = memo.get("header")
    if not isinstance(header, dict):
        return  # build() names a record with no header table
    one_form(header, f"{name}.header", HEADER_RULE_KEYS)
    for key in header:
        if isinstance(key, str) and key.lower() == "status":
            problems.append(
                f"{name}.header: the header has the key {shown(key)}. A memo of the page is a template, and it has no "
                "status word, in the header or anywhere else. Take the key out."
            )
    if header.get("memo_id_version") != MEMO_ID:
        problems.append(
            f"{name}.header.memo_id_version: a memo of the page is a template. Its header holds {MEMO_ID} as the memo ID, "
            f'and no version number. Write memo_id_version: "{MEMO_ID}".'
        )
    date = header.get("date")
    dated = real_date(date)
    if not dated:
        problems.append(
            f"{name}.header.date: the header of a template holds one date of the calendar, written as YYYY-MM-DD, "
            "and nothing else."
        )
    history = memo.get("revision_history")
    row = history[0] if isinstance(history, list) and len(history) == 1 and isinstance(history[0], dict) else None
    if row is not None:
        one_form(row, f"{name}.revision_history[1]", ROW_RULE_KEYS)
    if row is None or row.get("version") != FIRST_VERSION or (dated and row.get("date") != date):
        problems.append(
            f"{name}.revision_history: a template has one row, with the version {FIRST_VERSION} and the date of the header. "
            "A change to a template is not an update of a memo, so it adds no row and no version number."
        )


def diagram_rules(diagram: dict | None, diagram_file: str | None, name: str, problems: list[str]) -> None:
    """The rule for a template that holds for its lab diagram too: the letters draft stand nowhere in the text of an
    SVG file. A picture inside the file, and a PNG file, are not read."""
    if diagram is None or diagram["type"] != "svg":
        return
    if DRAFT.search(seen_letters(html.unescape(DATA_ADDRESS.sub("", diagram["data"])))):
        problems.append(
            f"{diagram_file}: the lab diagram of {name} holds the letters draft. A memo of the page is a template, and "
            "it names no draft, also not in its lab diagram and not inside a longer word. Use another word."
        )


def diagram_line(memo: dict) -> str:
    """The line of the record that names the files of the lab diagram. The page reads its first 400 characters."""
    node = memo
    for key in TEST_CONFIGURATION:
        node = node.get(key, {}) if isinstance(node, dict) else {}
    value = node.get("diagram", "") if isinstance(node, dict) else ""
    return (value if isinstance(value, str) else "")[:400]


def diagram_for(memo: dict, name: str, files: set[str], problems: list[str], missing: list[str]) -> tuple[dict | None, str | None]:
    """The lab diagram that the record names: the SVG file if the folder has it, and the PNG file if not."""
    named = DIAGRAM_NAME.findall(diagram_line(memo))
    if not named:
        return None, None
    base = named[0][0]
    carried = None
    for kind in ("svg", "png"):
        file_name = f"{base}.{kind}"
        if file_name in files:
            data = read_bytes(file_name)
            text = data.decode("utf-8") if kind == "svg" else base64.b64encode(data).decode("ascii")
            carried = ({"name": base, "type": kind, "data": text}, file_name)
            break
    if carried is None:
        problems.append(f"{name}: the record names the diagram {base}, and the folder has no {base}.svg or {base}.png")
        return None, None
    # Every file that the line names must be in the folder. A PNG is drawn by the page when the folder has the SVG.
    for other, kind in named:
        file_name = f"{other}.{kind}"
        if file_name in files or (kind.lower() == "png" and f"{other}.svg" in files):
            continue
        if file_name in KNOWN_MISSING:
            if file_name not in missing:
                missing.append(file_name)
        else:
            problems.append(f"{name}: the record names {file_name}, and the folder does not hold it")
    return carried


def position(preset: dict) -> tuple[int, str]:
    return (ORDER.index(preset["id"]) if preset["id"] in ORDER else len(ORDER), preset["id"])


def build() -> tuple[dict, list[str], list[str]]:
    """The data for the page, the problems found in the sources, and the named files that are known to be missing."""
    yaml, loader = memo_loader()

    problems: list[str] = []
    missing: list[str] = []
    presets = []
    sources: dict[str, str] = {}
    files = set(folder())
    for name in yaml_files():
        wrong = name_problem(name)
        if wrong:
            problems.append(wrong)
            continue
        data = read_bytes(name)
        # The size is counted with CRLF line ends, the larger of the two forms of a checkout, so that the answer
        # does not depend on the computer.
        size = len(data) + data.count(b"\n")
        if size > MAX_RECORD_BYTES:
            problems.append(
                f"{name}: the record has {size:,} bytes with CRLF line ends, and Open a file of the page takes no file "
                f"above {MAX_RECORD_BYTES:,} bytes. A memo record is far smaller: look for text that does not belong in it."
            )
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as error:
            problems.append(f"{name}: the file is not UTF-8 text (byte {error.start})")
            continue
        doubled = text.find(chr(13) + chr(10))
        if doubled >= 0:
            # read_bytes has made LF of each CR LF, so this is CR CR LF, which a tool can write by mistake. PyYAML
            # reads it as one line end, and the page reads two. This test is the first one, so that the line that a
            # later message names is the line that an editor shows.
            problems.append(
                f"{name}: the record has line ends with two carriage returns (line {line_of(text, doubled)}), "
                "which the page reads as two line ends. Save the file with LF or CRLF line ends."
            )
            continue
        odd = ODD_LINE_END.search(text)
        if odd:
            # The line is counted as line_of says. PyYAML would count each of these characters as a line end too.
            problems.append(
                f"{name}: the record holds the character U+{ord(odd.group()):04X} ({ODD_LINE_END_NAMES[odd.group()]}), "
                f"which the page and this script read in different ways (line {line_of(text, odd.start())}). Take it out."
            )
            continue
        mark = text.find(BYTE_ORDER_MARK, 1)
        if mark >= 0:
            # An editor does not show the mark, so the message names its place in the line and two ways to take it out.
            start = max(text.rfind("\n", 0, mark), text.rfind("\r", 0, mark)) + 1
            if start == 0 and text.startswith(BYTE_ORDER_MARK):
                start = 1  # the mark that a file may start with is no character of line 1
            before = mark - start
            if not text[:mark].strip(BYTE_ORDER_MARK):
                place = "at the start of the line, after the one mark that a file may start with"
                why = " The page and this script read a second mark at the start of a file in different ways."
            else:
                place = (
                    "at the start of the line"
                    if before == 0
                    else "after the first character of the line"
                    if before == 1
                    else f"after the first {before} characters of the line"
                )
                why = ""
            problems.append(
                f"{name}: the record holds a byte order mark, the character U+FEFF, after its first character "
                f"(line {line_of(text, mark)}, {place}). An editor does not show the mark.{why} Type the line again, "
                "or search for the character U+FEFF and delete each one that the search finds."
            )
            continue
        glued = glued_start(text)
        if glued is not None:
            # PyYAML reads ---title: text at the start of a record as the key ---title, and the page reads the mark
            # and then the key title. The test stands before the YAML reader, so that the message is the same after
            # a directive line, where PyYAML stops with words of its own.
            problems.append(
                f"{name}: the record starts with three hyphens that have no space and no line end after them "
                f"(line {line_of(text, glued)}). YAML reads them there as the first characters of a text, and the page "
                "reads them as the start mark of a document, so the two do not read the same record. Put a line end "
                "after the three hyphens, or take them out."
            )
            continue
        reader = None
        try:
            # As yaml.load does it. The reader is kept, because it knows the place at which it stopped.
            reader = loader(text)
            try:
                memo = reader.get_single_data()
            finally:
                reader.dispose()
        except yaml.YAMLError as error:
            mark = getattr(error, "problem_mark", None)
            what = getattr(error, "problem", None) or str(error).splitlines()[0]
            lead = "" if getattr(error, "rule", False) else "the file is not valid YAML: "
            line = getattr(error, "line", None) or (mark.line + 1 if mark else None)
            if line is None and isinstance(getattr(error, "position", None), int):
                # A character that YAML does not allow: the reader gives its place as a count of characters.
                line = line_of(text, error.position)
            # YAML takes a text that starts with & or * for an anchor or an alias, and inside brackets or braces a
            # question mark for a sign and a hyphen with a space after it for the start of a list item. The reader's
            # own words do not say what to do about it.
            context = getattr(error, "context", None) or ""
            flow = context.startswith("while parsing a flow")  # inside brackets or braces
            advice = ""
            if context.startswith("while scanning an anchor"):
                advice = ". Put a text that starts with & in quotation marks"
            elif context.startswith("while scanning an alias"):
                advice = ". Put a text that starts with * in quotation marks"
            elif "but got '?'" in what or (flow and "but found '?'" in what):
                advice = ". Put a text with a question mark inside brackets or braces in quotation marks"
            elif flow and "but found '-'" in what:
                # The hyphen stands where an item or a value starts.
                advice = (
                    ". Inside brackets or braces, put a hyphen that stands alone, or a text that starts with a hyphen "
                    "and a space, in quotation marks"
                )
            elif flow and "but got '-'" in what:
                # The hyphen stands after an item or a value that has ended. Quotation marks around the hyphen alone, or
                # around the hyphen and what follows it, do not mend that.
                advice = (
                    ". Inside brackets or braces, a hyphen with a space after it follows a text in quotation marks or a "
                    "closing bracket or brace, where only a comma or the closing sign can follow. Put the whole text, "
                    "with the hyphen and what follows it, in one pair of quotation marks"
                )
            problems.append(f"{name}: {lead}{what}{advice}" + (f" (line {line})" if line else ""))
            continue
        except (ValueError, KeyError, IndexError, TypeError, AttributeError, OverflowError) as error:
            # A second guard for an error of another kind inside the YAML reader. The record is named all the same,
            # so that no traceback is the answer. The one known cause is an escape for a character that does not exist:
            # the reader then stands right after the backslash and the U.
            at = getattr(reader, "pointer", None)
            big = BIG_ESCAPE.match(text, at - 2) if isinstance(at, int) and at >= 2 else None
            hint = (
                f"Look at the backslash-U escape in line {line_of(text, at)}: no character has a number above 0010FFFF."
                if big and int(big.group(1), 16) > 0x10FFFF
                else "Look for an unusual YAML form in it."
            )
            problems.append(f"{name}: the YAML reader cannot read the record ({type(error).__name__}). {hint}")
            continue
        except RecursionError:
            # The YAML reader ran out of room, which takes several hundred levels.
            problems.append(too_deep(name))
            continue
        tokens = list(yaml.scan(text, Loader=loader))
        directive = next((token for token in tokens if isinstance(token, yaml.DirectiveToken) and token.name == "TAG"), None)
        if directive is not None:
            # PyYAML takes digits and underscores in the short name of such a line, and a comma or a square bracket at
            # the start of the long name. The page takes none of these, and then it cannot read the file.
            problems.append(
                f"{name}: the record has a %TAG directive (line {line_of(text, directive.start_mark.index)}). A record "
                "has no tags, so it needs no such line, and the page cannot read every such line. Take the line out."
            )
            continue
        ends = [token for token in tokens if isinstance(token, yaml.DocumentEndToken)]
        if len(ends) > 1:
            # YAML skips a second end mark, and the page takes it for the start of a second document.
            problems.append(
                f"{name}: the record has more than one line with the end mark of a document, three dots "
                f"(line {line_of(text, ends[1].start_mark.index)}). The page cannot read the file then. Take those lines out."
            )
            continue
        if deeper(memo, MAX_LEVELS):
            # The page counts the levels of a file in the same way and refuses the file. Every step below this
            # line, and every copy of a memo in the page, needs a nested call for each level.
            problems.append(too_deep(name))
            continue
        if not isinstance(memo, dict) or not isinstance(memo.get("title"), str):
            problems.append(f"{name}: the record has no title")
            continue
        before = len(problems)
        try:
            check_values(memo, name, problems)
            # The rules for a template hold for the text as the page keeps it.
            template_rules(tidy(memo), name, problems)
        except RecursionError:
            problems.append(f"{name}: the record is nested too deeply")
        if not isinstance(memo.get("header"), dict):
            problems.append(f"{name}: the record has no header table")
        if not any(isinstance(item, dict) for key, item in memo.items() if key not in NOT_SECTIONS):
            # The page takes a file for a memo only when it has a section, which is a key with keys of its own.
            problems.append(
                f"{name}: the record has no section. Beside title, status, note, header, and revision_history, "
                "it needs one key or more with keys of its own."
            )
        if len(problems) > before:
            continue
        memo = tidy(memo)
        try:
            diagram, diagram_file = diagram_for(memo, name, files, problems, missing)
        except UnicodeDecodeError:
            problems.append(f"{name}: the SVG file of the diagram is not UTF-8 text")
            continue
        diagram_rules(diagram, diagram_file, name, problems)
        sources[name] = file_hash(name)
        if diagram_file:
            sources[diagram_file] = file_hash(diagram_file)
        presets.append({"id": os.path.splitext(name)[0], "source": name, "memo": memo, "diagram": diagram})
    presets.sort(key=position)
    ids = [p["id"] for p in presets]
    for one in sorted(set(ids)):
        if ids.count(one) > 1:
            problems.append(f"{one}: the folder has two records with this name (.yaml and .yml)")
    digest = "" if problems else data_hash(presets)
    return {"sources": sources, "digest": digest, "presets": presets}, problems, missing


def encode(data: dict) -> str:
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # The text sits inside a script element: no "</" and no "<!--" may appear in it.
    return text.replace("</", "<\\/").replace("<!--", "<\\u0021--")


def check_copy(embedded, files: set[str]) -> list[str]:
    """Compare the page with the sources. This needs only the standard library."""
    found: list[str] = []
    if not isinstance(embedded, dict):
        return ["the memo data in the page cannot be read"]
    stated = embedded.get("sources")
    presets = embedded.get("presets")
    if not isinstance(stated, dict) or not isinstance(presets, list):
        return ["the memo data in the page has no list of sources or no memos"]
    on_disk = {n for n in files if is_record(n)}
    for name in sorted(on_disk - set(stated)):
        found.append(name_problem(name) or f"{name} is not in the page")
    for name, digest in sorted(stated.items()):
        if not isinstance(name, str) or not SAFE_NAME.match(name):
            found.append(f"the page names a source file that this script does not read: {name!r}")
        elif name not in files:
            found.append(f"the page has a copy of {name}, and the file is gone")
        elif is_record(name) and name_problem(name):
            found.append(name_problem(name))
        elif file_hash(name) != digest:
            found.append(f"the copy of {name} in the page is out of date")
    if embedded.get("digest") != data_hash(presets):
        found.append("the memos in the page differ from what the script wrote (the hash of the data does not match)")
    for preset in presets:
        diagram = preset.get("diagram") if isinstance(preset, dict) else None
        if not isinstance(diagram, dict):
            continue
        base, kind, data = diagram.get("name"), diagram.get("type"), diagram.get("data")
        if not isinstance(base, str) or not SAFE_NAME.match(base) or kind not in ("svg", "png") or not isinstance(data, str):
            found.append("a diagram in the page has a name or a kind that this script does not read")
            continue
        file_name = f"{base}.{kind}"
        if file_name not in files:
            found.append(f"the page has a copy of {file_name}, and the file is gone")
            continue
        raw = read_bytes(file_name)
        try:
            current = raw.decode("utf-8") if kind == "svg" else base64.b64encode(raw).decode("ascii")
        except UnicodeDecodeError:
            found.append(f"{file_name} is not UTF-8 text")
            continue
        if current != data:
            found.append(f"the copy of {file_name} in the page is out of date")
        if kind == "png" and f"{base}.svg" in files:
            found.append(f"the folder now has {base}.svg, and the page still carries {base}.png")
    return list(dict.fromkeys(found))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the memo records and their lab diagrams into the Approved Scoping Memo Builder page, or check that the page is up to date."
    )
    parser.add_argument("--check", action="store_true", help="change nothing; exit with status 1 if the page is out of date")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")

    def say(text: str) -> None:
        print(f"SCOPING MEMO: {text}")

    try:
        with open(PAGE, encoding="utf-8", newline="") as handle:
            page = handle.read()
    except (OSError, UnicodeDecodeError) as error:
        say(f"cannot read {relative(PAGE)}: {getattr(error, 'strerror', None) or error}")
        return 1
    match = BLOCK.search(page)
    if not match:
        say(f"{relative(PAGE)} has no memo-presets block")
        return 1
    try:
        files = set(folder())
    except OSError as error:
        say(f"cannot read the folder {relative(SOURCES)}: {error.strerror or error}")
        return 1

    try:
        data, problems, missing = build()
    except ImportError:
        data, problems, missing = None, [], []
    except OSError as error:
        say(f"cannot read a file in {relative(SOURCES)}: {error.strerror or error}")
        return 1

    if args.check:
        try:
            embedded = json.loads(match.group(2))
        except (ValueError, RecursionError):  # not JSON, or nested too deeply to be the data of this script
            embedded = None
        try:
            found = check_copy(embedded, files)
        except RecursionError:
            found = check_copy(None, files)
        except OSError as error:
            say(f"cannot read a file in {relative(SOURCES)}: {error.strerror or error}")
            return 1
        found += [p for p in problems if p not in found]
        if data is not None and not found and encode(data) != match.group(2):
            found.append(f"the memos in the page differ from {relative(SOURCES)}/")
        if found:
            for line in found:
                say(line)
            # A mistake in a record, or in its file name, must be corrected first: the script does not mend it.
            if problems or any(name_problem(n) for n in files if is_record(n)):
                print("Correct what the lines above name in the records, and then run: python3 scripts/python/sync_scoping_memo.py")
            else:
                print("Run: python3 scripts/python/sync_scoping_memo.py")
            return 1
        records = len([n for n in files if is_record(n)])
        how = (
            "the hashes and the data match"
            if data is not None
            else "the hashes of the sources and of the memo data match; PyYAML is not installed, so the data was not built again from the sources"
        )
        known = f"; named by a record and known to be missing: {', '.join(missing)}" if missing else ""
        print(f"scoping memo page: OK ({records} memo records and their diagrams in {relative(SOURCES)}/; {how}{known})")
        return 0

    if data is None:
        say("PyYAML is needed to rewrite the page (pip install pyyaml)")
        return 1
    if problems:
        for problem in problems:
            say(problem)
        return 1
    new_page = page[: match.start(2)] + encode(data) + page[match.end(2):]
    if new_page != page:
        # The text is made into bytes before the file is opened, so a text that cannot be written leaves the page as it is.
        try:
            new_bytes = new_page.encode("utf-8")
        except UnicodeEncodeError as error:
            say(f"the new text of the page cannot be written as UTF-8 (character {error.start}); the page is not changed")
            return 1
        try:
            with open(PAGE, "wb") as handle:
                handle.write(new_bytes)
        except OSError as error:
            say(f"cannot write {relative(PAGE)}: {error.strerror or error}")
            return 1
        print(f"sync_scoping_memo.py: wrote {len(data['presets'])} memos into {relative(PAGE)}")
    else:
        print("sync_scoping_memo.py: the page is up to date")
    for name in missing:
        print(f"sync_scoping_memo.py: note: a record names {name}, which is known to be missing from {relative(SOURCES)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())

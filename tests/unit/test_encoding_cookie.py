from prism.core.textio import decode_source


def test_cookie_after_code_is_ignored() -> None:
    source = "city = 'München'\n# coding: latin-1\n"
    assert decode_source(source.encode()) == source


def test_cookie_after_docstring_is_ignored() -> None:
    source = '"""Résumé"""\r\n# coding: cp1252\r\n'
    assert decode_source(source.encode()) == source


def test_cookie_after_shebang_is_honoured() -> None:
    source = "#!/usr/bin/python\n# coding: latin-1\nname = 'René'\n"
    assert decode_source(source.encode("latin-1")) == source


def test_cookie_after_blank_line_is_honoured() -> None:
    source = "  \r\n# coding: latin-1\r\ncity = 'Zürich'\r\n"
    assert decode_source(source.encode("latin-1")) == source

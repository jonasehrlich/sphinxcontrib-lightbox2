from types import SimpleNamespace
from typing import Any

import pytest
from docutils import nodes

from sphinxcontrib.lightbox2 import end_lightbox_anchor, start_lightbox_anchor


@pytest.mark.parametrize(
    ("anchor_newlines", "expected_start", "expected_end"),
    [
        (True, '<a href="image.png" data-lightbox="image-set">\n', "</a>\n"),
        (False, '<a href="image.png" data-lightbox="image-set">', "</a>"),
    ],
)
def test_anchor_newlines(
    anchor_newlines: bool,
    expected_start: str,
    expected_end: str,
) -> None:
    translator: Any = SimpleNamespace(
        body=[],
        builder=SimpleNamespace(config=SimpleNamespace(lightbox2_anchor_newlines=anchor_newlines)),
    )

    start_lightbox_anchor(translator, "image.png")
    assert translator.body == [expected_start]

    end_lightbox_anchor(translator, nodes.image())
    assert translator.body == [expected_start, expected_end]

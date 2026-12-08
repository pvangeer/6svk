"""
Copyright (C) Stichting Deltares 2026. All rights reserved.

This file is part of the 6svk toolbox.

This program is free software; you can redistribute it and/or modify it under the terms of
the GNU Lesser General Public License as published by the Free Software Foundation; either
version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
See the GNU Lesser General Public License for more details.

You should have received a copy of the GNU Lesser General Public License along with this
program; if not, see <https://www.gnu.org/licenses/>.

All names, logos, and references to "Deltares" are registered trademarks of Stichting
Deltares and remain full property of Stichting Deltares at all times. All rights reserved.
"""
from svk.io import RendererServer
from svk.visualization.helpers import measure_text
from svk.visualization.helpers import wrapped_lines


def test_measure_text_comparison():
    text = "Dit is een voorbeeld text"
    font_sizes = [12, 16, 24]

    for font_size in font_sizes:
        s1 = measure_text(text=text, font_size=font_size)
        s2 = measure_text(text=text, font_size=font_size, font_weight="bold")


def test_wrapped_lines_uses_batch_text_measurement():
    max_width = measure_text("one two ", 12)[0]

    lines = wrapped_lines("one two three", max_width=max_width, font_size=12)

    assert lines == ["one two ", "three "]


def test_wrapped_lines_forwards_font_family(monkeypatch):
    received = {}

    def fake_wrap_text(cls, **kwargs):
        received.update(kwargs)
        return []

    monkeypatch.setattr(RendererServer, "wrap_text", classmethod(fake_wrap_text))

    wrapped_lines("text", max_width=100, font_family="monospace")

    assert received["font_family"] == "monospace"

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
import svgwrite

from svk.data import LinksRegister, Translator
from svk.io import RendererServer
from svk.visualization import LayoutConfiguration
from svk.visualization.elements._text_element import TextElement


def test_text_element_uses_layout_font_family(monkeypatch):
    measured = {}

    def fake_measure_text(cls, *args, **kwargs):
        measured.update(kwargs)
        return 100, 12

    monkeypatch.setattr(RendererServer, "measure_text", classmethod(fake_measure_text))
    element = TextElement(
        text="Configured font",
        layout_configuration=LayoutConfiguration(font_family="monospace"),
        links_register=LinksRegister(),
        translator=Translator(),
    )
    drawing = svgwrite.Drawing()

    element.draw(drawing, 0, 0)

    assert measured["font_family"] == "monospace"
    assert 'font-family="monospace"' in drawing.tostring()

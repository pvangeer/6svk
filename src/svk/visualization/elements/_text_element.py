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
from svk.visualization.elements._visual_element import VisualElement
from svk.visualization.helpers._measuretext import measure_text


class TextElement(VisualElement):
    text: str
    font_weight: str = "normal"
    font_style: str = "normal"
    text_anchor: str = "start"
    dominant_baseline: str = "text-before-edge"

    def measure(self) -> None:
        self._width = measure_text(
            self.text,
            self.layout_configuration.font_size,
            font_family=self.layout_configuration.font_family,
            font_weight=self.font_weight,
            font_style=self.font_style,
        )[0]
        self._height = self.layout_configuration.font_size * 1.2

    def _draw(self, x: float, y: float) -> None:
        self._dwg.add(
            self._dwg.text(
                self.text,
                insert=(x, y),
                font_size=self.layout_configuration.font_size,
                font_family=self.layout_configuration.font_family,
                font_weight=self.font_weight,
                font_style=self.font_style,
                text_anchor=self.text_anchor,
                dominant_baseline=self.dominant_baseline,
            )
        )

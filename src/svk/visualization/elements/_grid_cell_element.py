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
from svk.data import Color, KnownColors
from svk.visualization.elements._visual_element import VisualElement


class GridCellElement(VisualElement):
    fill: Color = KnownColors.White
    i_row: int
    i_column: int

    def measure(self) -> None:
        self._width = self.layout_configuration.grid_cell_minimal_width
        self._height = self.layout_configuration.grid_cell_minimal_height

    def _draw(self, x: float, y: float):
        self._dwg.add(
            self._dwg.rect(
                insert=(x, y),
                size=(self.width, self.height),
                rx=10,  # horizontal corner radius TODO: move to layout_configuration
                ry=10,  # vertical corner radius
                fill=str(self.fill),
                fill_opacity=0.2 if self.fill == KnownColors.White else 0.7,
                stroke=str(self.fill),
                stroke_width=1,
            )
        )

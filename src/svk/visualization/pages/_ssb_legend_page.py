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
from svgwrite import Drawing
from pydantic import PrivateAttr

from svk.data import KnownColors
from svk.visualization.pages._page import Page
from svk.visualization.elements.legend._ssb_legend_element import StormSurgeBarrierLegendElement


class StormSurgeBarrierLegendPage(Page):
    _legend_element: StormSurgeBarrierLegendElement = PrivateAttr()
    title_link_target: str | None = "#legend_page"  # TODO: Put this in a general setting instead of hard coding this in different places.
    title: str = "Verklaring"
    subtitle: str = "Gebruikte symbolen, kleuren en vraagcodes"

    def initialize(self):
        super().initialize()
        self._legend_element = self.create(
            StormSurgeBarrierLegendElement,
            color=KnownColors.GreyAccent,
            use_contrast_color=True,
        )
        return self

    def get_content_size(self) -> tuple[float, float]:
        return (self._legend_element.width, self._legend_element.height)

    def draw_content(self, dwg: Drawing, left: float, top: float):
        self._legend_element.draw(dwg=dwg, x=left, y=top)

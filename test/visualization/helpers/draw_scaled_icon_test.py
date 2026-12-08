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
from svk.data import (
    CircleIconElement,
    Icon,
    IconProvider,
    PathIconElement,
    RectIconElement,
)
from svk.visualization.helpers import draw_scaled_icon
from svk.io import svg_to_pdf
from test.paths import test_output_dir


def test_draw_icon():
    dwg = Drawing(size=("100px", "100px"))
    draw_scaled_icon(dwg, icon=IconProvider.create_maeslant_barrier_icon(), insert=(5, 10), size=(12, 12))
    draw_scaled_icon(dwg, icon=IconProvider.create_haringvliet_sluices_icon(), insert=(25, 15), size=(24, 24))
    draw_scaled_icon(dwg, icon=IconProvider.create_ramspol_icon(), insert=(80, 30), size=(16, 16))
    draw_scaled_icon(dwg, icon=IconProvider.create_hartel_barrier_icon(), insert=(10, 70), size=(35, 35))
    draw_scaled_icon(dwg, icon=IconProvider.create_eastern_scheldt_barrier_icon(), insert=(40, 60), size=(24, 24))
    draw_scaled_icon(dwg, icon=IconProvider.create_hollandse_ijssel_barrier_icon(), insert=(80, 80), size=(16, 16))
    draw_scaled_icon(dwg, icon=IconProvider.create_rws_sluice_icon(), insert=(10, 40), size=(20, 20))
    svg_to_pdf(dwg, test_output_dir / "icon.pdf")


def test_icon_element_round_trip_preserves_subclasses():
    icon = Icon(
        id="round-trip",
        elements=(
            PathIconElement(d="M0 0"),
            RectIconElement(x=1, y=2, width=3, height=4),
            CircleIconElement(cx=5, cy=6, r=7),
        ),
    )

    restored = Icon.model_validate(icon.model_dump())

    assert isinstance(restored.elements[0], PathIconElement)
    assert isinstance(restored.elements[1], RectIconElement)
    assert isinstance(restored.elements[2], CircleIconElement)

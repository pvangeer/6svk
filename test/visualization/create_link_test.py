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
from svk.io import svg_to_pdf
from test.paths import test_output_dir


def test_create_internal_link():
    # Create an SVG canvas
    dwg = svgwrite.Drawing("example.svg", size=("400px", "200px"))

    # Create a target element with an id
    target_text = dwg.text("Target Section", insert=(50, 150), fill="black", id="target")  # <-- This sets the element id
    dwg.add(target_text)

    # Create a rectangle that will act as a link
    link_rect = dwg.rect(insert=(50, 50), size=(150, 30), fill="blue")
    dwg.add(link_rect)

    # Create text for the clickable rectangle
    link_text = dwg.text("Go to Target", insert=(60, 70), fill="white")
    dwg.add(link_text)

    # Wrap the rect + text in an <a> tag to make it a link
    link = dwg.add(dwg.a(href="#target"))  # internal SVG link
    link.add(link_rect)
    link.add(link_text)

    svg_to_pdf(dwg, test_output_dir / "internal_link.pdf")

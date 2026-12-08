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
from pydantic import BaseModel
from enum import Enum
from svk.data._color import Color
from svk.data._known_colors import KnownColors


class IconElementType(Enum):
    Path = 0
    Rect = 1
    Circle = 2


class IconElement(BaseModel):
    type: IconElementType


class PathIconElement(IconElement):
    type: IconElementType = IconElementType.Path

    d: str
    """The path definition (definition of strokes)"""
    fill: Color = KnownColors.NoneColor
    """The fill color to be used"""
    transform: str | None = None
    """Any transformation to be applied."""
    stroke: Color = KnownColors.Black
    """The stroke color to be used."""
    stroke_linecap: str = "round"
    """Stroke linecap to be used"""
    stroke_linejoin: str = "round"
    """Stroke linejoin to be used"""
    stroke_width: float = 20.0
    """Stroke width"""


class RectIconElement(IconElement):
    type: IconElementType = IconElementType.Rect

    x: float
    """x-position of the Rect"""
    y: float
    """y-position of the Rect"""
    width: float
    """Width of the Rect"""
    height: float
    """Height of the Rect"""
    stroke: Color = KnownColors.Black
    """Stroke color to be used"""
    stroke_width: float = 20
    """Stroke width to be used"""
    stroke_linejoin: str = "round"
    """Stroke linejoin to be used"""
    stroke_linecap: str = "round"
    """Stroke linecap to be used"""
    fill: Color = KnownColors.Black
    """Fill color to be used"""


class CircleIconElement(IconElement):
    type: IconElementType = IconElementType.Circle

    cx: float
    """x-position of the centre of the circle"""
    cy: float
    """y-position of the centre of the circle"""
    r: float
    """radius of the circle"""
    fill: Color = KnownColors.Black
    """Fill color to be used"""
    stroke: Color = KnownColors.Black
    """Stroke color"""
    stroke_width: float = 0


class ClipPath(BaseModel):
    x: float
    """x-position of the Rect"""
    y: float
    """y-position of the Rect"""
    width: float
    """Width of the Rect"""
    height: float
    """Height of the Rect"""


class Icon(BaseModel):
    id: str
    elements: tuple[IconElement, ...]
    clip_path: ClipPath | None = None
    margin: float = 0

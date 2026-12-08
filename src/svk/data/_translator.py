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
from pydantic import BaseModel, ConfigDict

from svk.data._label import Label


class Translator(BaseModel):
    model_config = ConfigDict(frozen=True)

    lang: str = "nl"  # COnsider using an enum value instead of strings. It can only be 2 values.
    """supported values: nl (for Dutch) and en (for English)"""

    def get_label(self, label: Label) -> str:
        return label.en if self.lang == "en" else label.nl

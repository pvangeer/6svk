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


class ResearchLine(BaseModel):
    """A research line is a specific area of research. It is identified by a number and a title, and is part of a cluster of research lines. The title is a Label object that contains both Dutch and English versions of the title. The cluster is an integer that groups related research lines together."""

    model_config = ConfigDict(frozen=True)
    number: int
    """Number of the research line. This is a unique identifier for the research line."""
    title: Label
    """Title of the research line. This is a Label object that contains both Dutch and English versions of the title."""
    cluster: int
    """Cluster of the research line. This is an integer that groups related research lines together."""

    @property
    def id(self) -> str:
        return "#RL-" + str(self.number)

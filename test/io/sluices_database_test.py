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
from svk.io._sluicesdatabase import SluicesKnowledgeAgendaDatabase
from svk.data import Priority, TimeFrame
from test.paths import test_data_dir


def test_read_sluices_database():
    """
    Test function for the sluices database. It reads the database file and prints the data.
    """

    d = SluicesKnowledgeAgendaDatabase(test_data_dir / "example_sp.xlsx")
    d.read()
    assert d is not None
    assert len(d) > 65
    q = d[0]
    assert q.id == "SP_C1"
    assert q.sluice == "SP"
    assert q.question.startswith("Hoe bepaal je de kwaliteit en variabiliteit van het historische")
    assert q.prio_water_safety == Priority.Low
    assert q.prio_water_availability == Priority.Medium
    assert q.prio_shipping == Priority.Medium
    assert q.prio_other_functions == Priority.Low
    assert q.prio_management_maintenance == Priority.High
    assert q.prio_operation == Priority.Low
    assert q.time_frame == TimeFrame.Now
    assert q.research_line is not None
    assert q.research_line.number == 1
    assert q.contributes_to_standardisation

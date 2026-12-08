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
from svk.io import EndOfLifeDatabase, svg_to_pdf
from svk.visualization import LayoutConfiguration
from svk.visualization.pages import LifeTimeAnalysisPage
from svk.data import IconProvider, LinksRegister, Translator
from test.paths import test_data_dir, test_output_dir


def test_read_efl_database():
    """
    Test function for the EFL database. It reads the database file and prints the data.

    :return: None
    """

    d = EndOfLifeDatabase(test_data_dir / "example_1.xlsx")
    d.read()
    assert d.grid is not None
    assert len(d.grid.cells) > 0
    assert len(d.grid.column_headers) > 0
    assert len(d.grid.row_headers) > 0


def test_first_try_efl_page():
    d = EndOfLifeDatabase(test_data_dir / "example_1.xlsx")
    d.read()
    assert d.grid is not None

    page = LifeTimeAnalysisPage(
        page_number=2,
        title="EOL",
        icon=IconProvider.create_haringvliet_sluices_icon(),
        layout_configuration=LayoutConfiguration(),
        links_register=LinksRegister(),
        translator=Translator(),
        grid=d.grid,
    )
    dwg = page.render()
    svg_to_pdf(dwg, test_output_dir / "EOL.pdf")

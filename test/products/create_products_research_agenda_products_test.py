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

import pytest
from datetime import datetime
from pathlib import Path
from svk.data import StormSurgeBarrier, Translator
from svk.visualization.documents import ResearchAgendaDocument

from test.utils.database_reader import (
    read_ssb_pathway_database,
    read_research_agenda_database,
    get_database_dir,
    read_end_of_life_database,
)
from test.paths import allsvk_dir, test_output_dir


def get_research_agenda_output_file(barrier: StormSurgeBarrier, add: str | None = None) -> str:
    t = Translator(lang="nl")
    name = f"{datetime.now().strftime("%Y-%m-%d")} - Onderzoeksagenda {t.get_label(barrier.title)}"
    if add is not None and add != "":
        name += f" - {add}"
    return name


@pytest.mark.product
@pytest.mark.parametrize(
    "barrier",
    [
        pytest.param(StormSurgeBarrier.EasternScheldtBarrier, id=StormSurgeBarrier.EasternScheldtBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.MaeslantBarrier, id=StormSurgeBarrier.MaeslantBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.HartelBarrier, id=StormSurgeBarrier.HartelBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.HaringvlietBarrier, id=StormSurgeBarrier.HaringvlietBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.HollandseIJsselBarrier, id=StormSurgeBarrier.HollandseIJsselBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.Ramspol, id=StormSurgeBarrier.Ramspol.title.value[0]),
    ],
)
def test_create_research_agenda_per_ssb(barrier: StormSurgeBarrier):
    generate_agenda_document(barrier=barrier, output_path=get_database_dir(barrier=barrier))


@pytest.mark.localproduct
@pytest.mark.parametrize(
    "barrier",
    [
        pytest.param(StormSurgeBarrier.EasternScheldtBarrier, id=StormSurgeBarrier.EasternScheldtBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.MaeslantBarrier, id=StormSurgeBarrier.MaeslantBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.HartelBarrier, id=StormSurgeBarrier.HartelBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.HaringvlietBarrier, id=StormSurgeBarrier.HaringvlietBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.HollandseIJsselBarrier, id=StormSurgeBarrier.HollandseIJsselBarrier.title.value[0]),
        pytest.param(StormSurgeBarrier.Ramspol, id=StormSurgeBarrier.Ramspol.title.value[0]),
    ],
)
def test_create_research_agenda_per_ssb_local(barrier: StormSurgeBarrier):
    generate_agenda_document(barrier, test_output_dir)


def generate_agenda_document(barrier: StormSurgeBarrier, output_path: Path):
    translator = Translator(lang="nl")
    efl = read_end_of_life_database(
        barrier=barrier,
        sheet_name="EFL",
    )
    etl = read_end_of_life_database(
        barrier=barrier,
        sheet_name="ETL",
    )
    calendar_document = ResearchAgendaDocument(
        translator=translator,
        output_dir=output_path,
        output_file=get_research_agenda_output_file(barrier=barrier),
        questions=read_research_agenda_database(barrier=barrier),
        storm_surge_barrier=barrier,
        efl_grid=efl,
        etl_grid=etl,
        topic=translator.get_label(barrier.title),
    )
    calendar_document.build()


@pytest.mark.product
def test_create_6svk():
    create_6svk_document(allsvk_dir)


@pytest.mark.localproduct
def test_create_6svk_local():
    create_6svk_document(test_output_dir)


def create_6svk_document(output_dir: Path):
    all_questions = (
        read_research_agenda_database(StormSurgeBarrier.HartelBarrier)
        + read_research_agenda_database(StormSurgeBarrier.HollandseIJsselBarrier)
        + read_research_agenda_database(StormSurgeBarrier.HaringvlietBarrier)
        + read_research_agenda_database(StormSurgeBarrier.MaeslantBarrier)
        + read_research_agenda_database(StormSurgeBarrier.Ramspol)
        + read_research_agenda_database(StormSurgeBarrier.EasternScheldtBarrier)
        + read_ssb_pathway_database()
    )
    six_svk_questions = tuple(q for q in all_questions if StormSurgeBarrier.All in q.storm_surge_barriers)
    translator = Translator(lang="nl")
    calendar = ResearchAgendaDocument(
        translator=translator,
        output_dir=output_dir,
        output_file=get_research_agenda_output_file(StormSurgeBarrier.All),
        questions=six_svk_questions,
        storm_surge_barrier=StormSurgeBarrier.All,
        topic=translator.get_label(StormSurgeBarrier.All.title),
    )
    calendar.build()


@pytest.mark.product
def test_create_all():
    create_all_document(allsvk_dir)


@pytest.mark.localproduct
def test_create_all_local():
    create_all_document(test_output_dir)


def create_all_document(output_dir: Path):
    translator = Translator(lang="nl")
    calendar = ResearchAgendaDocument(
        translator=translator,
        output_dir=output_dir,
        output_file=get_research_agenda_output_file(StormSurgeBarrier.All, "alle vragen"),
        questions=read_research_agenda_database(StormSurgeBarrier.HartelBarrier)
        + read_research_agenda_database(StormSurgeBarrier.HollandseIJsselBarrier)
        + read_research_agenda_database(StormSurgeBarrier.HaringvlietBarrier)
        + read_research_agenda_database(StormSurgeBarrier.MaeslantBarrier)
        + read_research_agenda_database(StormSurgeBarrier.Ramspol)
        + read_research_agenda_database(StormSurgeBarrier.EasternScheldtBarrier)
        + read_ssb_pathway_database(),
        storm_surge_barrier=StormSurgeBarrier.All,
        topic=translator.get_label(StormSurgeBarrier.All.title),
    )
    calendar.build()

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
from pathlib import Path
from functools import cache
from svk.data import (
    StormSurgeBarrier,
    StormSurgeBarrierResearchQuestion,
    ImpactPathwayResearchQuestion,
    TimeFrame,
    Grid,
    SluicesResearchQuestion,
)
from svk.io import KnowledgeAgendaDatabase, EndOfLifeDatabase, ImpactPathwayDatabase, SluicesKnowledgeAgendaDatabase

from test.paths import (
    mlk_database_path,
    hk_database_path,
    rp_database_path,
    hijk_database_path,
    hv_database_path,
    esb_database_path,
    ssb_database_path,
    ph_database_path,
)


def get_database_dir(barrier: StormSurgeBarrier) -> Path:
    database_path = get_database_path(barrier=barrier)
    return database_path.parent if database_path.is_file() else database_path


def get_database_path(barrier: StormSurgeBarrier) -> Path:
    match barrier:
        case StormSurgeBarrier.MaeslantBarrier:
            return mlk_database_path
        case StormSurgeBarrier.HartelBarrier:
            return hk_database_path
        case StormSurgeBarrier.Ramspol:
            return rp_database_path
        case StormSurgeBarrier.HollandseIJsselBarrier:
            return hijk_database_path
        case StormSurgeBarrier.HaringvlietBarrier:
            return hv_database_path
        case StormSurgeBarrier.EasternScheldtBarrier:
            return esb_database_path
        case _:
            raise


@cache
def read_research_agenda_database(barrier: StormSurgeBarrier) -> tuple[StormSurgeBarrierResearchQuestion, ...]:
    questions = KnowledgeAgendaDatabase(get_database_path(barrier=barrier))
    questions.read()
    if len(questions.errors) > 0:
        for e in questions.errors:
            print(e)
    return tuple(q for q in questions if q.time_frame != TimeFrame.NotRelevant)


@cache
def read_ssb_pathway_database() -> tuple[ImpactPathwayResearchQuestion, ...]:
    d = ImpactPathwayDatabase(ssb_database_path)
    d.read()
    if len(d.errors) > 0:
        for e in d.errors:
            print(e)
    return tuple(q for q in d if q.action_holder != "Not included")


def read_ph_database() -> list[SluicesResearchQuestion]:
    questions = SluicesKnowledgeAgendaDatabase(ph_database_path)
    questions.read()

    if len(questions.errors) > 0:
        for e in questions.errors:
            print(e)
    return [q for q in questions if q.time_frame != TimeFrame.NotRelevant]


@cache
def read_end_of_life_database(
    barrier: StormSurgeBarrier,
    sheet_name: str,
) -> Grid:
    first_data_column = get_first_header_row(barrier=barrier, sheet_name=sheet_name)
    row_header_column = get_row_header_column(barrier=barrier, sheet_name=sheet_name)
    row_header_categories_column = get_row_header_categories_column(barrier=barrier, sheet_name=sheet_name)

    d = EndOfLifeDatabase(file_path=get_database_path(barrier=barrier))
    d.sheet_name = sheet_name
    d.first_data_column = first_data_column
    d.row_header_column = row_header_column
    d.row_header_categories_column = row_header_categories_column
    d.read()
    assert d.grid is not None
    return d.grid


def get_row_header_categories_column(barrier: StormSurgeBarrier, sheet_name: str) -> str | None:
    match (barrier, sheet_name):
        case StormSurgeBarrier.HaringvlietBarrier, "EFL":
            return "A"
        case _, _:
            return None


def get_row_header_column(barrier: StormSurgeBarrier, sheet_name: str) -> str:
    match (barrier, sheet_name):
        case StormSurgeBarrier.HaringvlietBarrier, "EFL":
            return "B"
        case _, _:
            return "A"


def get_first_header_row(barrier: StormSurgeBarrier, sheet_name: str) -> str:
    match (barrier, sheet_name):
        case StormSurgeBarrier.HaringvlietBarrier, "ETL":
            return "C"
        case StormSurgeBarrier.HaringvlietBarrier, "EFL":
            return "D"
        case _, _:
            return "C"

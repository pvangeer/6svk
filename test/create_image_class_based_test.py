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

from svk.data import KnownColors
from svk.visualization import LayoutConfiguration
from svk.visualization.elements import QuestionSummaryElement, Group, Column, Cluster, ClusterColumn
from svk.visualization.pages import TimeLineOverviewPage
from svk.data import (
    TimeFrame,
    StormSurgeBarrierResearchLineFactory,
    StormSurgeBarrierResearchLines,
    StormSurgeBarrierResearchQuestion,
    Priority,
    TimeFrame,
    StormSurgeBarrier,
    LinksRegister,
    Translator,
    IconProvider,
    Color,
)
from svk.io import svg_to_pdf
from test.paths import test_output_dir


def generate_research_question(question, time_frame, research_line: StormSurgeBarrierResearchLines):
    generate_research_question.counter += 1
    return StormSurgeBarrierResearchQuestion(
        id=f"T{str(generate_research_question.counter)}",
        question=question,
        storm_surge_barriers=[StormSurgeBarrier.HaringvlietBarrier],
        reference_ids=[],
        reference_question=generate_research_question.counter,
        prio_water_safety=Priority.Low,
        prio_management_maintenance=Priority.High,
        prio_other_functions=Priority.Medium,
        prio_operation=Priority.High,
        time_frame=time_frame,
        research_line=StormSurgeBarrierResearchLineFactory.get_research_line_from_ssb_enum(research_line),
        keywords="",
    )


generate_research_question.counter = 0


def test_create_image():
    config = LayoutConfiguration()
    links_register = LinksRegister()
    translator = Translator(lang="nl")

    adaptation_now_group = Group(
        layout_configuration=config,
        links_register=links_register,
        translator=translator,
        title="test",
        color=KnownColors.Black,
        questions=tuple(
            [
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="This is my first question",
                        time_frame=TimeFrame.Now,
                        research_line=StormSurgeBarrierResearchLines.Adaptation,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSBlue1,
                ),
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="This is my second question",
                        time_frame=TimeFrame.Now,
                        research_line=StormSurgeBarrierResearchLines.Adaptation,
                    ),
                    id_element_width=40.0,
                    page_number=0,
                    color=KnownColors.RWSBlue1,
                ),
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="Now we try to pose a rediculous long question to see if outlines still match and all sizes and placement is correct. I will not stop trying until I get this right.",
                        time_frame=TimeFrame.Now,
                        research_line=StormSurgeBarrierResearchLines.Adaptation,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSBlue1,
                ),
            ]
        ),
    )

    cyber_near_group = Group(
        layout_configuration=config,
        links_register=links_register,
        translator=translator,
        title="test",
        color=KnownColors.Blue,
        questions=tuple(
            [
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="This is my first question",
                        time_frame=TimeFrame.NearFuture,
                        research_line=StormSurgeBarrierResearchLines.Cyber,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSBlue2,
                ),
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="This is my second question",
                        time_frame=TimeFrame.NearFuture,
                        research_line=StormSurgeBarrierResearchLines.Cyber,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSBlue2,
                ),
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="Now we try to pose a rediculous long question to see if outlines still match and all sizes and placement is correct. I will not stop trying until I get this right.",
                        time_frame=TimeFrame.NearFuture,
                        research_line=StormSurgeBarrierResearchLines.Cyber,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSBlue2,
                ),
            ]
        ),
    )

    adaptation_near_group = Group(
        layout_configuration=config,
        links_register=links_register,
        translator=translator,
        title="test",
        color=KnownColors.Blue,
        questions=tuple(
            [
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="This is my first question",
                        time_frame=TimeFrame.NearFuture,
                        research_line=StormSurgeBarrierResearchLines.Adaptation,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSYellow2,
                ),
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="This is my second question",
                        time_frame=TimeFrame.NearFuture,
                        research_line=StormSurgeBarrierResearchLines.Adaptation,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSYellow2,
                ),
                QuestionSummaryElement(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    research_question=generate_research_question(
                        question="Now we try to pose a rediculous long question to see if outlines still match and all sizes and placement is correct. I will not stop trying until I get this right.",
                        time_frame=TimeFrame.NearFuture,
                        research_line=StormSurgeBarrierResearchLines.Adaptation,
                    ),
                    page_number=0,
                    id_element_width=40.0,
                    color=KnownColors.RWSYellow2,
                ),
            ]
        ),
    )

    fig = TimeLineOverviewPage(
        page_number=0,
        layout_configuration=config,
        links_register=links_register,
        translator=translator,
        title="Test-image",
        icon=IconProvider.create_6svk_icon(),
        columns=tuple(
            [
                Column(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    header_title="test",
                    header_subtitle="sub 1",
                    header_color=Color(a=7, r=88, g=55, b=83),
                    number=0,
                ),
                Column(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    header_title="test",
                    header_subtitle="sub 1",
                    header_color=Color.from_str("#478956"),
                    number=1,
                ),
            ]
        ),
        clusters=tuple(
            [
                Cluster(
                    layout_configuration=config,
                    links_register=links_register,
                    translator=translator,
                    color=Color(r=132, g=243, b=124),
                    columns=tuple(
                        [
                            ClusterColumn(column_number=0, groups=tuple([adaptation_now_group])),
                            ClusterColumn(column_number=1, groups=(cyber_near_group, adaptation_near_group)),
                        ]
                    ),
                )
            ]
        ),
    )

    dwg = fig.render()

    pt = test_output_dir / "Onderzoeksagenda_auto.pdf"
    svg_to_pdf(dwg, pt)

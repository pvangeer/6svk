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
from svk.data import StormSurgeBarrier, Grid, IconProvider
from svk.visualization.pages._lifetime_analysis_page import LifeTimeAnalysisPage
from svk.visualization.documents._document import Document
from svk.visualization.pages._page import Page


class LifeTimeAnalysDocument(Document):
    storm_surge_barrier: StormSurgeBarrier
    disclaimer: str | None = (
        "Dit is een eerste concept van de onderzoeksagenda stormvloedkeringen. Deze versie is ontstaan in samenwerking met de asset management teams van de keringen. De prioritering van de onderzoeksvragen moet nog gereviewd worden door o.a. de asset management teams en RWS WVL/GPO. De indeling in tijdsperiode is op dit moment in ontwikkeling. Voor vragen, neem contact op met Marit de Jong of Riva de Vries."
    )
    disclaimer_links: list[tuple[str, str]] | None = [
        ("Riva de Vries", "mailto:riva.de.vries@rws.nl"),
        ("Marit de Jong", "mailto:marit.de.jong@rws.nl"),
    ]
    functional_lifetime_grid: Grid
    technical_lifetime_grid: Grid

    def create_pages(self) -> list[Page]:
        return [
            LifeTimeAnalysisPage(
                page_number=0,
                title=f"EFL - {self.translator.get_label(self.storm_surge_barrier.title)}",
                layout_configuration=self.layout_configuration,
                links_register=self.links_register,
                translator=self.translator,
                icon=IconProvider.create_icon(self.storm_surge_barrier),
                disclaimer=self.disclaimer,
                disclaimer_links=self.disclaimer_links,
                grid=self.functional_lifetime_grid,
            ),
            LifeTimeAnalysisPage(
                page_number=0,
                title=f"ETL - {self.translator.get_label(self.storm_surge_barrier.title)}",
                layout_configuration=self.layout_configuration,
                links_register=self.links_register,
                translator=self.translator,
                icon=IconProvider.create_icon(self.storm_surge_barrier),
                disclaimer=self.disclaimer,
                disclaimer_links=self.disclaimer_links,
                grid=self.technical_lifetime_grid,
            ),
        ]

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
from svk.io import RendererServer

skip_local = False


def pytest_collection_modifyitems(config, items):
    # Running specific tests/files?
    explicitly_selected = any("::" in arg for arg in config.args)

    if explicitly_selected:
        return

    skip_product = pytest.mark.skip(reason="Product tests are excluded from normal test runs.")

    for item in items:
        if "product" in item.keywords:
            item.add_marker(skip_product)
        if "localproduct" in item.keywords and skip_local:
            item.add_marker(skip_product)


@pytest.fixture(scope="session", autouse=True)
def renderer_server():
    RendererServer.start()

    yield

    RendererServer.stop()

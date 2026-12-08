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
from svk.data import (
    Priority,
    TimeFrame,
    StormSurgeBarrier,
)

from pathlib import Path
from abc import ABC, abstractmethod
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string


class DatabaseReadError(Exception):
    """
    This class (Exception) can be raised by the research question database when it tries to read a database. It contains the row and column of the Excel file that could not be read as well as the message indicating why it cannot be read.
    """

    def __init__(self, message: str, i_row: int | None = None, i_column: int | None = None):
        super().__init__(message)
        self.i_row = i_row
        """The index of the row that could not be read/translated (zero based)."""
        self.i_column = i_column
        """The index of the column that could not be read/translated (zero based)."""

    @property
    def cell_reference(self) -> str:
        """
        Returns the cell reference of the Excel cell that could not be read.

        :param self: The DatabaseReadError
        :return: The cell that lead to the read error.
        :rtype: str
        """
        reference = ""
        if self.i_column is not None:
            reference = ExcelDatabase._number_to_letter(self.i_column + 1)

        if self.i_row is not None:
            return reference + str(self.i_row + 1)

        return reference


class ExcelDatabase(ABC):
    def __init__(self, file_path: Path, sheet_name: str = "Database", first_data_row: int = 3, last_data_row: int | None = None):
        self.errors: list[DatabaseReadError] = []
        """A list of errors that can be filled during import/reading the database file."""

        if not self._check_file_path(file_path):
            raise ValueError("Excel file could not be found.")

        self.sheet_name: str = sheet_name
        """Name of the sheet that contains the database. Default is 'Database'."""
        self.first_data_row: int = first_data_row
        """The first datarow to search for records."""
        self.last_data_row: int | None = last_data_row
        """The last datarow to search for records. If None, all rows will be searched."""
        self.file_path: Path = file_path
        """The file path of the Excel database file."""

    def _check_file_path(self, p: Path) -> bool:
        """
        Check existance of the Excel file indicated as the database.

        :param self: The Database object
        :param file_path: file path that needs to be checked
        :type file_path: str
        :return: True in case the file exists, False if it doesn't exist or is not an Excel file.
        :rtype: bool
        """
        return p.exists() and p.is_file() and p.suffix.lower() in {".xls", ".xlsx", ".xlsm", ".xlsb"}

    def read(self):
        """
        Reads the database file.

        :param self: The Database object.
        :param sheet_name: The name of the Sheet that contains the database ("Database" by default)
        :type sheet_name: str
        """
        wb = load_workbook(self.file_path, data_only=True)
        sheet = wb[self.sheet_name]

        for i_row, row in enumerate(sheet.iter_rows(min_row=self.first_data_row, max_row=self.last_data_row, values_only=False)):
            i_row += self.first_data_row
            try:
                self.read_and_append_row(row, i_row)
            except DatabaseReadError as e:
                e.i_row = i_row
                self.errors.append(e)
                continue

    @abstractmethod
    def read_and_append_row(self, row, i_row: int) -> None:
        pass

    @staticmethod
    def _get_as_str(row: tuple, i_column: int) -> str:
        value = row[i_column].value
        if not isinstance(value, str):
            return str(value)

        return value

    @staticmethod
    def _get_str_optional(row: tuple, i_column: int) -> str | None:
        value = row[i_column].value
        if not isinstance(value, str) or value == "":
            return None

        return str(value)

    @staticmethod
    def _get_int(row: tuple, i_column: int) -> int:
        value = row[i_column].value
        if not isinstance(value, int):
            raise DatabaseReadError("Read cell is of incorrect type.", i_column=i_column)

        return int(value)

    @staticmethod
    def _get_int_optional(row: tuple, i_column: int) -> int | None:
        value = row[i_column].value
        if not isinstance(value, int) or value is None:
            return None

        return int(value)

    @staticmethod
    def _empty(row: tuple, i_column: int) -> bool:
        cell = row[i_column]
        return cell.value == None

    @staticmethod
    def _get_priority(row: tuple, i_column: int) -> Priority:
        value = row[i_column].value
        if isinstance(value, float):
            value = int(value)
        if not isinstance(value, int):
            return Priority.Unknown

        match int(value):
            case 0:
                return Priority.No
            case 1:
                return Priority.Low
            case 2:
                return Priority.Medium
            case 3:
                return Priority.High
            case _:
                return Priority.Unknown

    @staticmethod
    def _get_time_frame(row: tuple, i_column: int) -> TimeFrame:
        value = row[i_column].value
        if not isinstance(value, int):
            return TimeFrame.Unknown

        match int(value):
            case 0:
                return TimeFrame.NotRelevant
            case 1:
                return TimeFrame.Now
            case 2:
                return TimeFrame.NearFuture
            case 3:
                return TimeFrame.Future
            case _:
                return TimeFrame.Unknown

    @staticmethod
    def _get_storm_surge_barriers(row: tuple, i_column: int) -> list[StormSurgeBarrier]:
        barrier_strings = [s.strip() for s in ExcelDatabase._get_as_str(row, i_column).split(",") if s.strip()]
        barriers = []
        for b in barrier_strings:
            match b:
                case "HV":
                    barriers.append(StormSurgeBarrier.HaringvlietBarrier)
                case "HIJK":
                    barriers.append(StormSurgeBarrier.HollandseIJsselBarrier)
                case "6SVK" | "6SSB":
                    barriers.append(StormSurgeBarrier.All)
                case "OSK" | "ESB":
                    barriers.append(StormSurgeBarrier.EasternScheldtBarrier)
                case "MLK" | "MLB":
                    barriers.append(StormSurgeBarrier.MaeslantBarrier)
                case "HK":
                    barriers.append(StormSurgeBarrier.HartelBarrier)
                case "RP":
                    barriers.append(StormSurgeBarrier.Ramspol)
                case _:
                    raise DatabaseReadError(
                        "Cannot read storm surge barrier. Should be on of ['6SVK','HV','HIJK','HK','MLK','OSK','RP'].", i_column=i_column
                    )
        return barriers

    @staticmethod
    def _string_to_column_index(s: str) -> int:
        """
        Helper function that translates a column string to a column index (zero based) in Excel.

        :param s: The column string (e.g., "A", "B", "Z")
        :type s: str
        :return: The column index (zero based).
        :rtype: int
        """
        return column_index_from_string(s) - 1

    @staticmethod
    def _number_to_letter(n: int) -> str:
        """
        Helper function that translates a column index (one based) to column name in Excel.

        :param n: The column index (one based, like in Excel)
        :type n: int
        :return: The Excel column name.
        :rtype: str
        """
        return chr(ord("A") + n - 1)

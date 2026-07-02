from abc import ABC
from typing import Any

from openpyxl.worksheet.worksheet import Worksheet


class BaseParser(ABC):
    """
    Parser基类

    提供所有Parser公共能力：
        - 查找表头
        - 建立Header映射
        - 读取单元格
        - 类型转换
        - 行判空
    """

    HEADER_NAMES: set[str] = set()

    # ==========================================================
    # Header
    # ==========================================================

    def find_header_row(self, sheet: Worksheet) -> int:
        """
        查找Header所在行
        """

        for row in sheet.iter_rows():

            values = {
                self._string(cell.value)
                for cell in row
                if cell.value is not None
            }

            if self.HEADER_NAMES.issubset(values):
                return row[0].row

        raise RuntimeError(
            f"[{sheet.title}] 未找到表头：{sorted(self.HEADER_NAMES)}"
        )

    # ==========================================================
    # Header Mapping
    # ==========================================================

    def build_header_mapping(
            self,
            sheet: Worksheet,
            header_row: int
    ) -> dict[str, int]:

        mapping: dict[str, int] = {}

        for cell in sheet[header_row]:

            if cell.value is None:
                continue

            mapping[self._string(cell.value)] = cell.column

        missing = self.HEADER_NAMES - mapping.keys()

        if missing:
            raise RuntimeError(
                f"[{sheet.title}] 缺少字段：{', '.join(sorted(missing))}"
            )

        return mapping

    # ==========================================================
    # Cell
    # ==========================================================

    def cell(
            self,
            sheet: Worksheet,
            row: int,
            col: int
    ) -> str:

        return self._string(
            sheet.cell(row=row, column=col).value
        )

    # ==========================================================
    # Convert
    # ==========================================================

    @staticmethod
    def to_int(value: str) -> int:

        if value == "":
            return 0

        return int(float(value))

    @staticmethod
    def to_float(value: str) -> float:

        if value == "":
            return 0.0

        return float(value)

    @staticmethod
    def to_bool(value: str) -> bool:

        return value.lower() in {
            "true",
            "1",
            "yes",
            "y"
        }

    # ==========================================================
    # Utils
    # ==========================================================

    @staticmethod
    def is_blank(*values: Any) -> bool:
        """
        判断多个值是否全部为空
        """

        return all(
            BaseParser._string(v) == ""
            for v in values
        )

    @staticmethod
    def _string(value: Any) -> str:

        if value is None:
            return ""

        return str(value).strip()
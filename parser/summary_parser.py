from openpyxl.worksheet.worksheet import Worksheet

from model.summary_info_model import SummaryInfoModel
from parser.base_parser import BaseParser
from utils.logger import Logger


class SummaryParser(BaseParser):
    """
    汇总Sheet解析器
    """

    SHEET_NAME = "汇总"

    HEADER_NAMES = {
        "预发货单号",
        "Amazon Reference ID"
    }

    def parse(self, sheet: Worksheet) -> list[SummaryInfoModel]:
        """
        解析汇总Sheet
        """

        if sheet.title != self.SHEET_NAME:
            Logger.warning(f"当前Sheet【{sheet.title}】不是汇总Sheet，跳过解析。")
            return []

        header_row = self.find_header_row(sheet)

        header_mapping = self.build_header_mapping(
            sheet,
            header_row
        )

        return self._parse_summary_list(
            sheet,
            header_row + 1,
            header_mapping
        )

    # ------------------------------------------------------------------

    def _parse_summary_list(
            self,
            sheet: Worksheet,
            start_row: int,
            mapping: dict[str, int]
    ) -> list[SummaryInfoModel]:

        summary_list: list[SummaryInfoModel] = []

        for row in range(start_row, sheet.max_row + 1):

            shipment_no = self.cell(
                sheet,
                row,
                mapping["预发货单号"]
            )

            # 汇总区域结束
            if self.is_blank(shipment_no):
                break

            summary_list.append(

                SummaryInfoModel(

                    shipment_no=shipment_no,

                    amazon_reference_id=self.cell(
                        sheet,
                        row,
                        mapping["Amazon Reference ID"]
                    )

                )

            )

        return summary_list
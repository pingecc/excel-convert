from openpyxl.worksheet.worksheet import Worksheet

from model.box_info_model import BoxInfoModel
from parser.base_parser import BaseParser


class BoxParser(BaseParser):
    """
    箱子信息解析器
    """

    HEADER_NAMES = {
        "rtdBillNo",
        "收货仓库代码",
        "箱号",
        "自定义箱号",
        "尺寸(cm)",
        "货物类型",
        "重量kg",
        "货物件数"
    }

    def parse(self, sheet: Worksheet) -> list[BoxInfoModel]:
        """
        解析订单Sheet上半部分箱子信息
        """

        header_row = self.find_header_row(sheet)

        header_mapping = self.build_header_mapping(
            sheet,
            header_row
        )

        return self._parse_box_list(
            sheet,
            header_row + 1,
            header_mapping
        )

    # ------------------------------------------------------------------

    def _parse_box_list(

            self,

            sheet: Worksheet,

            start_row: int,

            mapping: dict[str, int]

    ) -> list[BoxInfoModel]:

        box_list: list[BoxInfoModel] = []

        box_no_set: set[str] = set()

        current_rtd_bill_no = ""

        for row in range(start_row, sheet.max_row + 1):

            rtd_bill_no = self.cell(

                sheet,

                row,

                mapping["rtdBillNo"]

            )

            # Excel 合并单元格，RTD单号只出现在第一行

            if not self.is_blank(rtd_bill_no):
                current_rtd_bill_no = rtd_bill_no

            box_no = self.cell(

                sheet,

                row,

                mapping["箱号"]

            )

            # 箱子区域结束

            if self.is_blank(box_no):
                break

            # 箱号唯一校验

            if box_no in box_no_set:
                raise RuntimeError(

                    f"[{sheet.title}] 第 {row} 行箱号重复：{box_no}"

                )

            box_no_set.add(box_no)

            # RTD单号不能为空

            if self.is_blank(current_rtd_bill_no):
                raise RuntimeError(

                    f"[{sheet.title}] 第 {row} 行箱号【{box_no}】没有对应的 rtdBillNo。"

                )

            box_list.append(

                BoxInfoModel(

                    rtd_bill_no=current_rtd_bill_no,

                    warehouse_code=self.cell(

                        sheet,

                        row,

                        mapping["收货仓库代码"]

                    ),

                    box_no=box_no,

                    custom_box_no=self.cell(

                        sheet,

                        row,
                        mapping["自定义箱号"]

                    ),

                    size=self.cell(

                        sheet,

                        row,

                        mapping["尺寸(cm)"]

                    ),

                    cargo_type=self.cell(

                        sheet,

                        row,

                        mapping["货物类型"]

                    ),

                    weight=self.to_float(

                        self.cell(

                            sheet,

                            row,

                            mapping["重量kg"]

                        )

                    ),

                    package_count=self.to_int(

                        self.cell(

                            sheet,

                            row,

                            mapping["货物件数"]

                        )

                    )

                )

            )

        return box_list

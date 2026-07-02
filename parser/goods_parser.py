from openpyxl.worksheet.worksheet import Worksheet

from model.goods_info_model import GoodsInfoModel
from parser.base_parser import BaseParser


class GoodsParser(BaseParser):
    """
    商品信息解析器
    """

    HEADER_NAMES = {
        "箱号",
        "quantity",
        "cost",
        "title",
        "chTitle",
        "productCn",
        "productEn",
        "material",
        "purpose",
        "FBA货件号"
    }

    def parse(self, sheet: Worksheet) -> list[GoodsInfoModel]:
        """
        解析订单Sheet中的商品信息
        """

        header_row = self.find_header_row(sheet)

        header_mapping = self.build_header_mapping(
            sheet,
            header_row
        )

        return self._parse_goods(
            sheet,
            header_row + 1,
            header_mapping
        )

    # ------------------------------------------------------------------

    def _parse_goods(
            self,
            sheet: Worksheet,
            start_row: int,
            mapping: dict[str, int]
    ) -> list[GoodsInfoModel]:

        goods_list: list[GoodsInfoModel] = []

        current_box_no = ""

        for row in range(start_row, sheet.max_row + 1):

            box_no = self.cell(
                sheet,
                row,
                mapping["箱号"]
            )

            # Excel 合并单元格，箱号只出现在第一行
            if not self.is_blank(box_no):
                current_box_no = box_no

            quantity = self.cell(
                sheet,
                row,
                mapping["quantity"]
            )

            cost = self.cell(
                sheet,
                row,
                mapping["cost"]
            )

            title = self.cell(
                sheet,
                row,
                mapping["title"]
            )

            ch_title = self.cell(
                sheet,
                row,
                mapping["chTitle"]
            )

            product_cn = self.cell(
                sheet,
                row,
                mapping["productCn"]
            )

            product_en = self.cell(
                sheet,
                row,
                mapping["productEn"]
            )

            material = self.cell(
                sheet,
                row,
                mapping["material"]
            )

            purpose = self.cell(
                sheet,
                row,
                mapping["purpose"]
            )

            fba_shipment_id = self.cell(
                sheet,
                row,
                mapping["FBA货件号"]
            )

            # 整行为空，跳过
            if self.is_blank(
                    box_no,
                    quantity,
                    cost,
                    title,
                    ch_title,
                    product_cn,
                    product_en,
                    material,
                    purpose,
                    fba_shipment_id
            ):
                continue

            # 商品没有对应箱号
            if self.is_blank(current_box_no):
                raise RuntimeError(
                    f"[{sheet.title}] 第 {row} 行商品没有对应的箱号。"
                )

            goods_list.append(

                GoodsInfoModel(

                    box_no=current_box_no,

                    quantity=self.to_int(quantity),

                    cost=self.to_float(cost),

                    title=title,

                    ch_title=ch_title,

                    product_cn=product_cn,

                    product_en=product_en,

                    material=material,

                    purpose=purpose,

                    fba_shipment_id=fba_shipment_id

                )

            )

        return goods_list
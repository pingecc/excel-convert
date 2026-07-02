from tkinter import Tk
from tkinter import filedialog
from utils.logger import Logger
from openpyxl import load_workbook
from parser.box_parser import BoxParser
from parser.summary_parser import SummaryParser
from parser.goods_parser import GoodsParser

def select_excel_file() -> str | None:
    """
    打开文件选择对话框
    返回选择的 Excel 文件路径，取消选择返回 None
    """

    # 创建 Tk 根窗口
    root = Tk()

    # 不显示主窗口
    root.withdraw()

    # 保证文件选择框显示在最前面
    root.attributes("-topmost", True)

    file_path = filedialog.askopenfilename(
        title="请选择客户订单 Excel 文件",
        filetypes=[
            ("Excel 文件", "*.xlsx"),
            ("所有文件", "*.*")
        ]
    )

    # 销毁 Tk
    root.destroy()

    if not file_path:
        return None
    Logger.kv("已选择", file_path)
    return file_path


if __name__ == "__main__":
    Logger.title("Excel订单转换工具")

    path = select_excel_file()
    if not path:
        Logger.warning("未选择文件，退出...")
    else:
        wb = load_workbook(path)
        Logger.info("正在读取Excel...")
        box_parser = BoxParser()
        goods_parser = GoodsParser()
        for sheet in wb.worksheets:
            Logger.info(f"开始解析[{sheet.title}-sheet]...", )
            if sheet.title == "汇总":
                summary_list = SummaryParser().parse(sheet)
                for summary in summary_list:
                    print(summary)
            else:
                boxes = box_parser.parse(sheet)
                goods = goods_parser.parse(sheet)
                for box in boxes:
                    print(box)
                for good in goods:
                    print(good)







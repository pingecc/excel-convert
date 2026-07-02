from dataclasses import dataclass


@dataclass(slots=True)
class BoxInfoModel:
    """
    箱子信息
    """

    rtd_bill_no: str

    warehouse_code: str

    box_no: str

    custom_box_no: str

    size: str

    cargo_type: str

    weight: float

    package_count: int
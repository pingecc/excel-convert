from dataclasses import dataclass


@dataclass(slots=True)
class SummaryInfoModel:
    """
    汇总Sheet信息
    """

    shipment_no: str
    """
    预发货单号
    """

    amazon_reference_id: str
    """
    Amazon Reference ID
    """
from dataclasses import dataclass


@dataclass(slots=True)
class GoodsInfoModel:
    """
    商品信息
    """

    box_no: str
    """箱号"""

    quantity: int
    """数量"""

    cost: float
    """申报单价"""

    title: str
    """英文品名"""

    ch_title: str
    """中文品名"""

    product_cn: str
    """产品中文名"""

    product_en: str
    """产品英文名"""

    material: str
    """材质"""

    purpose: str
    """用途"""

    fba_shipment_id: str
    """FBA货件号"""
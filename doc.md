下一步完成目标模板文件的导出，下面是目标模板文件每列的取值说明：

客户编码：22_0482

渠道代码：

国内仓库：东莞塘厦仓

客户订单号：客户模板文件中每个订单sheet名称的第一段 比如订单sheet名称CH2606260088 YYC4-15件 则客户订单号 CH2606260088

报关方式:买单报关

购买保险:否

货物类型：按照GoodsInfoModel的box_no值从BoxInfoModel中获取对应的cargo_type值

仓库代码：按照GoodsInfoModel的box_no值从BoxInfoModel中获取对应的warehouse_code值

箱号：取GoodsInfoModel中的fba_shipment_id值

Reference ID：从GoodsInfoModel中拿到box_no值，然后根据box_no值从BoxInfoModel中获取对应的rtd_bill_no值，再根据rtd_bill_no值从SummaryInfoModel中获取对应的amazon_reference_id值

箱子长度：按照GoodsInfoModel的box_no值从BoxInfoModel中获取对应的size的第1位数字值，比如 `'58*47*34'`  则返回58

箱子长度：按照GoodsInfoModel的box_no值从BoxInfoModel中获取对应的size的第2位数字值，比如 `'58*47*34'`  则返回47

箱子长度：按照GoodsInfoModel的box_no值从BoxInfoModel中获取对应的size的第3位数字值，比如 `'58*47*34'`  则返回34

整箱重量kg：按照GoodsInfoModel的box_no值从BoxInfoModel中获取对应的warehouse_code值weight值

商品英文名称

商品中文名称






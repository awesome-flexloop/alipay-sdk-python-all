#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantActivityGoodsStockIncrease import MerchantActivityGoodsStockIncrease
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBrandsolutionGoodsstockAddModel(AlipayModel):
    activity_id: Optional[str] = None
    merchant_activity_goods_increase_stock: Optional[List[MerchantActivityGoodsStockIncrease]] = None
    out_biz_no: Optional[str] = None

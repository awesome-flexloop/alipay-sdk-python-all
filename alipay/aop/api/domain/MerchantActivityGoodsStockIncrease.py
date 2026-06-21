#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityGoodsStockIncrease import ActivityGoodsStockIncrease
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantActivityGoodsStockIncrease(AlipayModel):
    goods_benefit_increase_stock: Optional[List[ActivityGoodsStockIncrease]] = None
    merchant_id: Optional[str] = None

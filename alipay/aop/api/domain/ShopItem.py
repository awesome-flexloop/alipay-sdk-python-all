#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AosGoodItem import AosGoodItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopItem(AlipayModel):
    goods: Optional[List[AosGoodItem]] = None
    score: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_url: Optional[str] = None
    trace_id: Optional[str] = None

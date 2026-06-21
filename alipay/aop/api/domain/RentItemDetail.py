#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentItemDetail(AlipayModel):
    goods_category: Optional[str] = None
    item_name: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    quantity: Optional[str] = None
    supervised: Optional[str] = None
    unit_price: Optional[str] = None

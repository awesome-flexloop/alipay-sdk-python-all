#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuSaleInfoVO(AlipayModel):
    can_sell: Optional[str] = None
    division_code: Optional[str] = None
    fuzzy_quantity: Optional[str] = None
    mark_price: Optional[str] = None
    price: Optional[str] = None
    product_id: Optional[str] = None
    quantity: Optional[str] = None
    shop_id: Optional[str] = None
    sku_id: Optional[str] = None
    sku_status: Optional[str] = None
    title: Optional[str] = None

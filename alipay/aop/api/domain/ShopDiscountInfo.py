#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopDiscountInfo(AlipayModel):
    cover: Optional[str] = None
    description: Optional[str] = None
    is_all: Optional[str] = None
    item_id: Optional[str] = None
    promo_sub_type: Optional[str] = None
    promotion_type: Optional[str] = None
    purchase_mode: Optional[str] = None
    sales_quantity: Optional[str] = None
    subject: Optional[str] = None

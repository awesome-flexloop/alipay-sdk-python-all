#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcProductResult(AlipayModel):
    can_sell: Optional[str] = None
    price: Optional[str] = None
    product_id: Optional[str] = None
    product_pic_url: Optional[str] = None
    product_title: Optional[str] = None
    purchaser_id: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
    sku_title: Optional[str] = None

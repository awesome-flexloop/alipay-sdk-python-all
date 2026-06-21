#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubOrderContent(AlipayModel):
    discount_fee: Optional[str] = None
    origin_fee: Optional[str] = None
    pay_fee: Optional[str] = None
    sale_price: Optional[str] = None
    sale_quantity: Optional[str] = None
    sku_id: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
    title_img: Optional[str] = None

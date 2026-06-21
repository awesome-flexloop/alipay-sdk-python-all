#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTradeGoodsItem(AlipayModel):
    category: Optional[str] = None
    goods_name: Optional[str] = None
    goods_no: Optional[str] = None
    goods_sum_amount: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None
    specification: Optional[str] = None
    unit: Optional[str] = None

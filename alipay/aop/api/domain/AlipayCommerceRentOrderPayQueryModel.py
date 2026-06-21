#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderPayQueryModel(AlipayModel):
    buyer_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    trade_no: Optional[str] = None

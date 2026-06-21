#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketSKU(AlipayModel):
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    stock_type: Optional[str] = None
    tips: Optional[str] = None
    unit_price: Optional[str] = None

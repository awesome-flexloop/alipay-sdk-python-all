#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeInformation(AlipayModel):
    commodity_name: Optional[str] = None
    currency: Optional[str] = None
    is_l_c_order: Optional[str] = None
    is_l_c_received_by_one_touch: Optional[str] = None
    order_amount: Optional[str] = None
    order_id: Optional[str] = None

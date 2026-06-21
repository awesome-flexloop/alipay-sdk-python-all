#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HbGoodsTradeRule(AlipayModel):
    max_buy_frequency: Optional[str] = None
    max_buy_quantity: Optional[str] = None
    min_buy_quantity: Optional[str] = None
    one_max_quantity: Optional[str] = None
    service_fee_ratio: Optional[str] = None

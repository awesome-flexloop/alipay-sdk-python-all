#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizePriceStrategy(AlipayModel):
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    stragety_value: Optional[str] = None
    strategy_type: Optional[str] = None
    strategy_value: Optional[str] = None

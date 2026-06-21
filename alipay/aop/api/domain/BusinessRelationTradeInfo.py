#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessRelationTradeInfo(AlipayModel):
    avg_trade_amount: Optional[str] = None
    total_trade_amount: Optional[str] = None
    trade_count: Optional[str] = None
    user_count: Optional[str] = None
    user_trade_amount: Optional[str] = None

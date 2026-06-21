#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditTradePayExtendParams(AlipayModel):
    credit_trade_phase: Optional[str] = None
    credit_trade_scene: Optional[str] = None
    pay_solution: Optional[str] = None
    pay_solution_config: Optional[str] = None

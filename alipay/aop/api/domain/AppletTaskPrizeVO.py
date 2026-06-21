#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppletTaskPrizeVO(AlipayModel):
    budget_amount: Optional[str] = None
    modulus: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_type: Optional[str] = None

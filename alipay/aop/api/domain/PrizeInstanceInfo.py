#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeInstanceInfo(AlipayModel):
    discount_amount: Optional[str] = None
    discount_amount_unit: Optional[str] = None
    expire_time: Optional[str] = None
    floor_amount: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResetZeroDstCampPrizeModel(AlipayModel):
    budget_id: Optional[str] = None
    id: Optional[str] = None
    max_discount_amt: Optional[str] = None
    reset_zero_amt: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReduceDstCampPrizeModel(AlipayModel):
    budget_id: Optional[str] = None
    id: Optional[str] = None
    max_discount_amt: Optional[str] = None
    reduce_amt_pre: Optional[str] = None
    reduce_amt_suf: Optional[str] = None

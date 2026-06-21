#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiabilityQuoteInfo(AlipayModel):
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    iop_premium: Optional[str] = None
    liability_no: Optional[str] = None
    liability_premium: Optional[str] = None
    sum_insured: Optional[str] = None

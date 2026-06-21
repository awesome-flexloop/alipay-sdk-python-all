#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIAmortizeExtInfo(AlipayModel):
    amortize_amount: Optional[str] = None
    amortize_period_type: Optional[str] = None
    amortize_total_day: Optional[str] = None
    amortize_type: Optional[str] = None
    amortize_volume: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_valid: Optional[str] = None
    refund_amortize_amount: Optional[str] = None
    total_amortize_amount: Optional[str] = None

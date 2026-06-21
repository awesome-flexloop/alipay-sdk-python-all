#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionRefundRoyaltyInfo(AlipayModel):
    amount: Optional[str] = None
    amount_percent: Optional[str] = None
    royalty_type: Optional[str] = None
    trans_in: Optional[str] = None
    trans_out: Optional[str] = None
    trans_type: Optional[str] = None

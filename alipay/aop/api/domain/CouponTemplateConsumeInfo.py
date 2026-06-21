#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CouponTemplateConsumeInfo(AlipayModel):
    available_amount: Optional[str] = None
    receive_amount: Optional[str] = None
    receive_count: Optional[str] = None
    refund_amount: Optional[str] = None
    used_amount: Optional[str] = None
    used_count: Optional[str] = None

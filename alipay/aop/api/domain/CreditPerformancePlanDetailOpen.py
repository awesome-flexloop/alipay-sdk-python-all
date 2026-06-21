#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPerformancePlanDetailOpen(AlipayModel):
    actual_amount: Optional[str] = None
    expected_pay_time: Optional[str] = None
    plan_detail_number: Optional[str] = None

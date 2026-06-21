#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPerformancePlanDetailOpen import CreditPerformancePlanDetailOpen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPerformancePlanInfoOpen(AlipayModel):
    plan_details: Optional[List[CreditPerformancePlanDetailOpen]] = None
    times: Optional[str] = None
    total_actual_amount: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionPlanInfo(AlipayModel):
    certificate_serial_no: Optional[str] = None
    deduction_amount: Optional[str] = None
    deduction_plan_status: Optional[str] = None
    original_amount: Optional[str] = None
    period: Optional[str] = None
    plan_deduction_time: Optional[str] = None

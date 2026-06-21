#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeductionPlanDataSyncRequest(AlipayModel):
    class_hours: Optional[str] = None
    create_time: Optional[str] = None
    deduction_amount: Optional[str] = None
    deduction_plan_id: Optional[str] = None
    deduction_plan_status: Optional[str] = None
    original_amount: Optional[str] = None
    period: Optional[str] = None
    plan_deduction_time: Optional[str] = None
    update_time: Optional[str] = None

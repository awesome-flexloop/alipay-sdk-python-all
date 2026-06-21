#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryWithholdPlanDTO(AlipayModel):
    deducted_amount: Optional[str] = None
    plan_id: Optional[str] = None
    repayed_amount: Optional[str] = None
    status: Optional[str] = None
    to_deduct_amount: Optional[str] = None
    total_to_repay_amount: Optional[str] = None
    withhold_date: Optional[str] = None

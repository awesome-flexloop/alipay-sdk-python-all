#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PeriodPayBillingRuleFixedDTO(AlipayModel):
    cycle_hour: Optional[str] = None
    deduction_date_type: Optional[str] = None
    deduction_day: Optional[str] = None
    down_payment_date: Optional[str] = None
    period_num: Optional[str] = None
    period_rent_amount: Optional[str] = None
    period_unit: Optional[str] = None

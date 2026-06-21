#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DynamicRentBillingRuleSingleStageDTO(AlipayModel):
    billing_cap: Optional[str] = None
    cycle_hour: Optional[str] = None
    period_rent_amount: Optional[str] = None
    period_unit: Optional[str] = None
    period_unit_num: Optional[str] = None

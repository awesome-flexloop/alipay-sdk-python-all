#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankBudgetConfigInfo(AlipayModel):
    daily_budget_type: Optional[str] = None
    daily_budget_value: Optional[str] = None
    daily_discount_remaining_register_count: Optional[str] = None
    min_send_count: Optional[str] = None
    total_budget: Optional[str] = None

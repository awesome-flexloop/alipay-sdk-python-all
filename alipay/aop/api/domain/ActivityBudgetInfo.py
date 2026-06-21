#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityBudgetInfo(AlipayModel):
    budget_amount: Optional[str] = None
    fund_account: Optional[str] = None
    fund_type: Optional[str] = None

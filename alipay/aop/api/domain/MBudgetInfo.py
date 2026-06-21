#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MBudgetInfo(AlipayModel):
    budget_daily: Optional[str] = None
    budget_total: Optional[str] = None
    budget_type: Optional[str] = None

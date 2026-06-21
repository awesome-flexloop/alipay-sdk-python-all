#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupBudgetSummaryDTO(AlipayModel):
    benefiting_dept: Optional[str] = None
    benefiting_dept_name: Optional[str] = None
    bg_code: Optional[str] = None
    bu_code: Optional[str] = None
    budget_account: Optional[str] = None
    budget_account_name: Optional[str] = None
    budget_fy: Optional[str] = None
    group_budget_code: Optional[str] = None
    making_dept: Optional[str] = None
    making_dept_name: Optional[str] = None
    remain_amount: Optional[str] = None
    remain_amount_currency: Optional[str] = None

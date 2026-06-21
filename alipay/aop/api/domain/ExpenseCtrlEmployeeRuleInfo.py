#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseCtrlEmployeeRuleInfo(AlipayModel):
    effective: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    owner_type: Optional[str] = None
    standard_id: Optional[str] = None
    standard_name: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExpenseCtrRuleInfo import ExpenseCtrRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StandardRuleInfo(AlipayModel):
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    expense_ctrl_rule_info_list: Optional[List[ExpenseCtrRuleInfo]] = None
    payment_policy: Optional[str] = None
    standard_desc: Optional[str] = None
    standard_id: Optional[str] = None
    standard_name: Optional[str] = None

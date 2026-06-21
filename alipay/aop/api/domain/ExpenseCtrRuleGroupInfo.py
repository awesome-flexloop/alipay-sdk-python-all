#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExpenseCtrRuleInfo import ExpenseCtrRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseCtrRuleGroupInfo(AlipayModel):
    expense_ctrl_rule_info_list: Optional[List[ExpenseCtrRuleInfo]] = None
    expense_type: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None

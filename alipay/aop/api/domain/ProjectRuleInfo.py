#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExpenseCtrRuleGroupInfo import ExpenseCtrRuleGroupInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProjectRuleInfo(AlipayModel):
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    employee_list: Optional[str] = None
    employee_open_id_list: Optional[str] = None
    expense_ctrl_rule_info_group_list: Optional[List[ExpenseCtrRuleGroupInfo]] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None

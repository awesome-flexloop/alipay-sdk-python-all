#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExpenseCtrRuleGroupInfo import ExpenseCtrRuleGroupInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpenserulesProjectruleCreateModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    employee_list: Optional[str] = None
    employee_open_id_list: Optional[str] = None
    expense_ctrl_rule_info_group_list: Optional[List[ExpenseCtrRuleGroupInfo]] = None
    project_name: Optional[str] = None

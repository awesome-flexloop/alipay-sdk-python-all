#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExpenseCtrRuleGroupInfo import ExpenseCtrRuleGroupInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpenserulesProjectrulesModifyModel(AlipayModel):
    account_id: Optional[str] = None
    action: Optional[str] = None
    agreement_no: Optional[str] = None
    expense_ctrl_rule_info_group_list: Optional[List[ExpenseCtrRuleGroupInfo]] = None
    project_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExpenseCtrRuleInfo import ExpenseCtrRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpenserulesSceneruleModifyModel(AlipayModel):
    account_id: Optional[str] = None
    action: Optional[str] = None
    agreement_no: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_ctrl_rule_info_list: Optional[List[ExpenseCtrRuleInfo]] = None
    payment_policy: Optional[str] = None
    standard_desc: Optional[str] = None
    standard_id: Optional[str] = None
    standard_name: Optional[str] = None

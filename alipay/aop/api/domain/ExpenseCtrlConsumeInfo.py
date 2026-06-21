#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExpenseConsumeInfo import ExpenseConsumeInfo
from alipay.aop.api.domain.ExpenseInvoiceInfo import ExpenseInvoiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseCtrlConsumeInfo(AlipayModel):
    expense_consume_info: Optional[ExpenseConsumeInfo] = None
    related_enterprise_consume_list: Optional[List[ExpenseConsumeInfo]] = None
    related_enterprise_invoice_list: Optional[List[ExpenseInvoiceInfo]] = None

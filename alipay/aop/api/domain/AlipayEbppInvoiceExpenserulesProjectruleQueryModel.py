#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpenserulesProjectruleQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    employee_id: Optional[str] = None
    employee_open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    project_id: Optional[str] = None

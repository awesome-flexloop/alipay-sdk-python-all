#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpenserulesGroupemployeeModifyModel(AlipayModel):
    account_id: Optional[str] = None
    add_employee_list: Optional[str] = None
    add_employee_open_id_list: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    group_id_list: Optional[str] = None
    remove_employee_list: Optional[str] = None
    remove_employee_open_id_list: Optional[str] = None

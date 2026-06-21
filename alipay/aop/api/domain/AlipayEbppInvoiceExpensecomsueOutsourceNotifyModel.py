#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecomsueOutsourceNotifyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    deal_time: Optional[str] = None
    employee_id: Optional[str] = None
    employee_id_type: Optional[str] = None
    employee_open_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    extend: Optional[str] = None
    is_off_set: Optional[str] = None
    out_source_id: Optional[str] = None
    platform: Optional[str] = None
    relate_no: Optional[str] = None
    standard_id: Optional[str] = None

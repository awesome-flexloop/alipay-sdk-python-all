#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecontrolCostassertQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    alipay_bill_no: Optional[str] = None
    employee_id: Optional[str] = None
    employee_open_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    out_source_id: Optional[str] = None
    platform: Optional[str] = None

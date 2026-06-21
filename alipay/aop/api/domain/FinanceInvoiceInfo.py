#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FinanceFileInfo import FinanceFileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinanceInvoiceInfo(AlipayModel):
    amount: Optional[str] = None
    amount_with_tax: Optional[str] = None
    billing_date: Optional[str] = None
    check_code: Optional[str] = None
    contract_no: Optional[str] = None
    file: Optional[FinanceFileInfo] = None
    invoice_code: Optional[str] = None
    invoice_number: Optional[str] = None
    invoice_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceComplianceCheckResult import InvoiceComplianceCheckResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcVoucherInfo(AlipayModel):
    account_id: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    invoice_compliance_check_result: Optional[InvoiceComplianceCheckResult] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    voucher_content: Optional[str] = None
    voucher_date: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_source: Optional[str] = None
    voucher_type: Optional[str] = None

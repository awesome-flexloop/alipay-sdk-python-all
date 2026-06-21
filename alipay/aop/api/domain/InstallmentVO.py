#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentVO(AlipayModel):
    accounting_date: Optional[str] = None
    installment_end_date: Optional[str] = None
    installment_no: Optional[str] = None
    installment_start_date: Optional[str] = None
    institution_loan_apply_no: Optional[str] = None
    institution_loan_no: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_apply_no: Optional[str] = None
    loan_end_date: Optional[str] = None
    loan_start_date: Optional[str] = None
    repayment_method: Optional[str] = None
    status: Optional[str] = None
    total_installment_no: Optional[str] = None
    unpaid_interest: Optional[str] = None
    unpaid_penalty: Optional[str] = None
    unpaid_principal: Optional[str] = None
    unpaid_total_amount: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Loan(AlipayModel):
    institution_loan_apply_no: Optional[str] = None
    institution_loan_no: Optional[str] = None
    interest_rate: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_apply_no: Optional[str] = None
    loan_end_date: Optional[str] = None
    loan_start_date: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    repayment_day: Optional[str] = None
    repayment_method: Optional[str] = None
    status: Optional[str] = None
    unpaid_installment_count: Optional[str] = None
    unpaid_interest: Optional[str] = None
    unpaid_penalty: Optional[str] = None
    unpaid_principal: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LoanTerm import LoanTerm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanBudgetQueryModel(AlipayModel):
    daily_risk_int_rate: Optional[str] = None
    loan_amt: Optional[str] = None
    loan_term: Optional[LoanTerm] = None
    out_request_no: Optional[str] = None
    repay_day: Optional[str] = None
    repay_mode: Optional[str] = None

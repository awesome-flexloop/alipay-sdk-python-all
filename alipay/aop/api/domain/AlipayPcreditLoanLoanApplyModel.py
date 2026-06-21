#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LoanTerm import LoanTerm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanLoanApplyModel(AlipayModel):
    apply_amt: Optional[str] = None
    back_url: Optional[str] = None
    loan_purpose: Optional[str] = None
    loan_term: Optional[LoanTerm] = None
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    repay_mode: Optional[str] = None

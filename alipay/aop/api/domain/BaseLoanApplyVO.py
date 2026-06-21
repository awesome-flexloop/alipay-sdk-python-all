#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LoanTerm import LoanTerm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BaseLoanApplyVO(AlipayModel):
    apply_amt: Optional[str] = None
    apply_date: Optional[str] = None
    apply_receipt_no: Optional[str] = None
    loan_term: Optional[LoanTerm] = None
    status: Optional[str] = None

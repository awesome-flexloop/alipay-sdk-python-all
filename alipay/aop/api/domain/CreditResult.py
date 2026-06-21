#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditResult(AlipayModel):
    credit_line: Optional[str] = None
    credit_no: Optional[str] = None
    credit_term: Optional[str] = None
    credit_term_unit: Optional[str] = None
    effective_date: Optional[str] = None
    expire_date: Optional[str] = None
    fee_rate: Optional[str] = None
    interest_rate: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    repayment_mode: Optional[str] = None

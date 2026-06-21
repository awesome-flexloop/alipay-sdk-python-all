#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanScheme(AlipayModel):
    credit_expire_date: Optional[str] = None
    credit_lmt_amt: Optional[str] = None
    credit_no: Optional[str] = None
    credit_source: Optional[str] = None
    credit_start_date: Optional[str] = None
    int_rate: Optional[str] = None
    loan_policy_code: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    loanable_amt: Optional[str] = None
    repay_day: Optional[str] = None
    repay_mode: Optional[str] = None
    sale_pd_code: Optional[str] = None
    sale_pd_version: Optional[str] = None

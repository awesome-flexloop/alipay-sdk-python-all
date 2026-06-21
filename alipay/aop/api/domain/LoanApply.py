#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanApply(AlipayModel):
    apply_date: Optional[str] = None
    apply_no: Optional[str] = None
    bank_name: Optional[str] = None
    capital_limit: Optional[str] = None
    disburse_date: Optional[str] = None
    due_date: Optional[str] = None
    is_delinquent: Optional[str] = None
    load_status: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_cont_no: Optional[str] = None
    loan_cont_rate: Optional[str] = None
    out_biz_no: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrgLoanDetail(AlipayModel):
    credit_amt: Optional[str] = None
    is_main_product: Optional[str] = None
    loan_amt: Optional[str] = None
    loan_date: Optional[str] = None
    loan_rate: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    org_drawdown_no: Optional[str] = None
    repay_type: Optional[str] = None

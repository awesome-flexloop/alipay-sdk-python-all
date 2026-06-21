#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepayLoanDetail(AlipayModel):
    institution_loan_apply_no: Optional[str] = None
    institution_loan_no: Optional[str] = None
    loan_apply_no: Optional[str] = None
    repaid_interest: Optional[str] = None
    repaid_penalty: Optional[str] = None
    repaid_principal: Optional[str] = None
    repaid_time: Optional[str] = None
    repaid_total_amount: Optional[str] = None
    repay_detail_no: Optional[str] = None

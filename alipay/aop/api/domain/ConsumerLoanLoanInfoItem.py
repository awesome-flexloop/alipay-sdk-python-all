#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanLoanInfoItem(AlipayModel):
    allowed_pay_off_early: Optional[str] = None
    last_insurance_amount: Optional[str] = None
    last_interest_amount: Optional[str] = None
    last_penalty_interest_amount: Optional[str] = None
    last_period_count: Optional[str] = None
    last_principal_amount: Optional[str] = None
    last_total_repay_amount: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_date: Optional[str] = None
    loan_id: Optional[str] = None
    repay_method: Optional[str] = None
    select_type: Optional[str] = None
    status: Optional[str] = None

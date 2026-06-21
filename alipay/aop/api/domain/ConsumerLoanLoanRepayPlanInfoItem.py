#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanLoanRepayPlanInfoItem(AlipayModel):
    insurance_amount: Optional[str] = None
    interest_amount: Optional[str] = None
    penalty_interest_amount: Optional[str] = None
    period_number: Optional[str] = None
    principal_amount: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_date: Optional[str] = None
    status: Optional[str] = None

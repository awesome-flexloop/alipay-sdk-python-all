#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsumerLoanLoanRepayPlanInfoItem import ConsumerLoanLoanRepayPlanInfoItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanLoanRepayPlanInfo(AlipayModel):
    last_period_count: Optional[str] = None
    last_principal_amount: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_date: Optional[str] = None
    loan_id: Optional[str] = None
    repay_method: Optional[str] = None
    repay_plan_record: Optional[List[ConsumerLoanLoanRepayPlanInfoItem]] = None
    total_period_count: Optional[str] = None

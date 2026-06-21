#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsumerLoanBillLoanRelation import ConsumerLoanBillLoanRelation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanBillInfoItem(AlipayModel):
    allowed_pay_off_early_date: Optional[str] = None
    bill_id: Optional[str] = None
    commission_amount: Optional[str] = None
    current_period_paid_amount: Optional[str] = None
    current_period_paid_time: Optional[str] = None
    damage_amount: Optional[str] = None
    expanditure_publish_date: Optional[str] = None
    group_id: Optional[str] = None
    insurance_amount: Optional[str] = None
    interest_amount: Optional[str] = None
    loan_count: Optional[str] = None
    penalty_interest_amount: Optional[str] = None
    principal_amount: Optional[str] = None
    related_loan_info: Optional[List[ConsumerLoanBillLoanRelation]] = None
    repay_amount: Optional[str] = None
    repay_bill_amount: Optional[str] = None
    repay_date: Optional[str] = None
    select_type: Optional[str] = None
    status: Optional[str] = None

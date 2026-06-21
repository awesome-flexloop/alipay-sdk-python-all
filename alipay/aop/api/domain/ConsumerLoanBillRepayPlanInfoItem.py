#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanBillRepayPlanInfoItem(AlipayModel):
    bill_id: Optional[str] = None
    loan_id: Optional[str] = None
    period_no: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_date: Optional[str] = None
    status: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsumerLoanBillInfoItem import ConsumerLoanBillInfoItem
from alipay.aop.api.domain.ConsumerLoanBillRepayPlanInfo import ConsumerLoanBillRepayPlanInfo
from alipay.aop.api.domain.ConsumerLoanLoanInfo import ConsumerLoanLoanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanBillInfo(AlipayModel):
    bill_list: Optional[List[ConsumerLoanBillInfoItem]] = None
    loan_info: Optional[ConsumerLoanLoanInfo] = None
    period_count: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_plan: Optional[ConsumerLoanBillRepayPlanInfo] = None

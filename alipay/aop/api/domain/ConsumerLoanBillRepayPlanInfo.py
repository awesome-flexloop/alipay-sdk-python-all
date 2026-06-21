#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsumerLoanBillRepayPlanInfoItem import ConsumerLoanBillRepayPlanInfoItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanBillRepayPlanInfo(AlipayModel):
    last_period_count: Optional[str] = None
    repay_plan_record: Optional[List[ConsumerLoanBillRepayPlanInfoItem]] = None

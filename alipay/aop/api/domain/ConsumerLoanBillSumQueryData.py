#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsumerLoanBillAggInfo import ConsumerLoanBillAggInfo
from alipay.aop.api.domain.ConsumerLoanNotMatchData import ConsumerLoanNotMatchData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanBillSumQueryData(AlipayModel):
    bill_data: Optional[ConsumerLoanBillAggInfo] = None
    not_match_data: Optional[ConsumerLoanNotMatchData] = None

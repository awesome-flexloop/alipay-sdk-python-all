#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsumerLoanLoanRepayPlanInfo import ConsumerLoanLoanRepayPlanInfo
from alipay.aop.api.domain.ConsumerLoanNotMatchData import ConsumerLoanNotMatchData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanRepayPlanQueryData(AlipayModel):
    bill_data: Optional[ConsumerLoanLoanRepayPlanInfo] = None
    not_match_data: Optional[ConsumerLoanNotMatchData] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsumerLoanLoanInfoItem import ConsumerLoanLoanInfoItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanLoanInfo(AlipayModel):
    last_principal_amount: Optional[str] = None
    last_total_principal_amount: Optional[str] = None
    loan_info: Optional[List[ConsumerLoanLoanInfoItem]] = None
    total_loan_count: Optional[str] = None

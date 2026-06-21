#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanBillLoanRelation(AlipayModel):
    loan_id: Optional[str] = None
    period_no: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepayDetail(AlipayModel):
    capital_amount: Optional[str] = None
    contract_no: Optional[str] = None
    interest_amount: Optional[str] = None
    loan_year: Optional[str] = None
    total_amount: Optional[str] = None

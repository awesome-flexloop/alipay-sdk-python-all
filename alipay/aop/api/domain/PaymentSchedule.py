#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentSchedule(AlipayModel):
    date: Optional[str] = None
    repaid_interest_total: Optional[str] = None
    repaid_penalty_total: Optional[str] = None
    repaid_principal_total: Optional[str] = None
    start_date: Optional[str] = None
    term: Optional[str] = None
    unpaid_interest_total: Optional[str] = None
    unpaid_penalty_total: Optional[str] = None
    unpaid_principal_total: Optional[str] = None

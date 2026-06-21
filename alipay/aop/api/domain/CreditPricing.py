#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPricing(AlipayModel):
    amount: Optional[str] = None
    default_credit_pricing: Optional[str] = None
    funding_rate: Optional[str] = None
    int_rate: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    repay_type: Optional[str] = None
    serv_rate: Optional[str] = None

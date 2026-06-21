#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditQuotaDetail(AlipayModel):
    credit_term: Optional[str] = None
    credit_term_unit: Optional[str] = None
    end_date: Optional[str] = None
    loan_quota_type: Optional[str] = None
    quota_amount: Optional[str] = None
    quota_amount_currency: Optional[str] = None
    start_date: Optional[str] = None

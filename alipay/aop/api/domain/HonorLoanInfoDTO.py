#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorLoanInfoDTO(AlipayModel):
    apr: Optional[str] = None
    bank_card_id: Optional[str] = None
    coupon_no: Optional[str] = None
    day_rate: Optional[str] = None
    effective_date: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_time: Optional[str] = None
    loan_use: Optional[str] = None
    repay_method: Optional[str] = None
    total_term: Optional[str] = None

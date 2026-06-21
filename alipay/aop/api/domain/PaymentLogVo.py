#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentLogVo(AlipayModel):
    end_date: Optional[str] = None
    expense_amount: Optional[str] = None
    expense_count: Optional[str] = None
    income_amount: Optional[str] = None
    income_count: Optional[str] = None
    start_date: Optional[str] = None

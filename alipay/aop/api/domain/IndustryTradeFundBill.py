#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryTradeFundBill(AlipayModel):
    amount: Optional[str] = None
    bank_code: Optional[str] = None
    fund_channel: Optional[str] = None
    fund_type: Optional[str] = None
    real_amount: Optional[str] = None

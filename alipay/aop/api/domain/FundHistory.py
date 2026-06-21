#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundHistory(AlipayModel):
    amount: Optional[str] = None
    create_time: Optional[str] = None
    fund_order_no: Optional[str] = None
    pay_time: Optional[str] = None
    status: Optional[str] = None

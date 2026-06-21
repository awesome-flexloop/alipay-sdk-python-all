#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AddRentTradeInfo(AlipayModel):
    pay_amount: Optional[str] = None
    pay_time: Optional[str] = None
    trade_no: Optional[str] = None

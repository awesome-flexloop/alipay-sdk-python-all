#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WithholdTradeDTO(AlipayModel):
    bill_no: Optional[str] = None
    deduct: Optional[str] = None
    deduct_amount: Optional[str] = None
    gmt_pay: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None

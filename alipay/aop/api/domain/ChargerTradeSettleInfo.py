#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargerTradeSettleInfo(AlipayModel):
    advance_pay_status: Optional[str] = None
    gmt_payment: Optional[str] = None
    pay_amount: Optional[str] = None

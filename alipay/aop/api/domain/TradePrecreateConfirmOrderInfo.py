#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradePrecreateConfirmOrderInfo(AlipayModel):
    body: Optional[str] = None
    pay_expire_time: Optional[str] = None
    quantity: Optional[str] = None

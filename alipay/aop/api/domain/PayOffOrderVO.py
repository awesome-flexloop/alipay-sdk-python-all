#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayOffOrderVO(AlipayModel):
    balance: Optional[str] = None
    currency: Optional[str] = None
    high_priority: Optional[str] = None
    pay_off_no: Optional[str] = None
    status: Optional[str] = None

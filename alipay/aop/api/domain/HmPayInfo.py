#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HmPayInfo(AlipayModel):
    pay_amount: Optional[str] = None
    pay_channel: Optional[str] = None
    pay_time: Optional[str] = None

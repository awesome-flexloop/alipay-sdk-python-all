#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayInfoResponse(AlipayModel):
    no_pay_close_time: Optional[str] = None
    trade_no: Optional[str] = None

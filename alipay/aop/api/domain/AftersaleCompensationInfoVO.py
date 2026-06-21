#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftersaleCompensationInfoVO(AlipayModel):
    out_trade_no: Optional[str] = None
    pay_notify_url: Optional[str] = None

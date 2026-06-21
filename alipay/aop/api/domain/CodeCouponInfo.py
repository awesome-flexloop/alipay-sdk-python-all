#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CodeCouponInfo(AlipayModel):
    taken_time: Optional[str] = None
    user_name: Optional[str] = None
    voucher_amt: Optional[str] = None

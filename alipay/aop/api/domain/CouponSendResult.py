#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CouponSendResult(AlipayModel):
    coupon_code: Optional[str] = None
    fail_reason_code: Optional[str] = None
    fail_reason_message: Optional[str] = None
    send_result: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarOrderRefundModel(AlipayModel):
    order_no: Optional[str] = None
    refund_fee: Optional[str] = None
    refund_reason: Optional[str] = None
    req_no: Optional[str] = None

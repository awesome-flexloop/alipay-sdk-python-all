#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LivestreamOrder(AlipayModel):
    order_amount: Optional[str] = None
    order_id: Optional[str] = None
    payment_time: Optional[str] = None
    receipt_confirm_time: Optional[str] = None
    streamer_id: Optional[str] = None

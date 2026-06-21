#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialGiftOrderRefundModel(AlipayModel):
    mid: Optional[str] = None
    order_id: Optional[str] = None
    refund_price: Optional[str] = None
    refund_type: Optional[str] = None

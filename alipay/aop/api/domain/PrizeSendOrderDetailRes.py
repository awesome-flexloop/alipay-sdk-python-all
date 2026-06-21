#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeSendOrderDetailRes(AlipayModel):
    price: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    send_order_id: Optional[str] = None
    send_status: Optional[str] = None

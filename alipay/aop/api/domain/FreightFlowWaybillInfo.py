#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreightFlowWaybillInfo(AlipayModel):
    amount: Optional[str] = None
    delivery_address: Optional[str] = None
    order_accept_time: Optional[str] = None
    order_finish_time: Optional[str] = None
    order_time: Optional[str] = None
    shipping_address: Optional[str] = None

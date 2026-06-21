#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryFulfillmentVO(AlipayModel):
    delivery_frequency: Optional[str] = None
    total_delivery_times: Optional[str] = None
    unit: Optional[str] = None

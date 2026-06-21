#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringDeliveryInfo(AlipayModel):
    delivery_distance: Optional[str] = None
    delivery_mobile: Optional[str] = None
    distributor: Optional[str] = None
    estimate_delivery_end_time: Optional[str] = None
    estimate_delivery_start_time: Optional[str] = None

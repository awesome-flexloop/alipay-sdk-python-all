#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficAirticketOrderDiscountInfo(AlipayModel):
    discount_price: Optional[str] = None
    item_desc: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None

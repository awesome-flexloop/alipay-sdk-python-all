#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficAirticketOrderCommodityInfo(AlipayModel):
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    quantity: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    total_price: Optional[str] = None
    unit_price: Optional[str] = None

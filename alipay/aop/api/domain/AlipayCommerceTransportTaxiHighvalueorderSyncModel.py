#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiHighvalueorderSyncModel(AlipayModel):
    channel_type: Optional[str] = None
    dispatch_amount: Optional[str] = None
    driver_id: Optional[str] = None
    estimate_amount: Optional[str] = None
    estimate_duration: Optional[str] = None
    estimate_mileage: Optional[str] = None
    estimate_pick_up_time: Optional[str] = None
    is_high_value: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    request_time: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None

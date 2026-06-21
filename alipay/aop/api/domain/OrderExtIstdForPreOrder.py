#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderExtIstdForPreOrder(AlipayModel):
    cash_on_delivery: Optional[str] = None
    cash_on_pickup: Optional[str] = None
    consumer_order_time: Optional[str] = None
    delivery_direction: Optional[str] = None
    delivery_type: Optional[str] = None
    desc: Optional[str] = None
    expected_delivery_time: Optional[str] = None
    expected_finish_time: Optional[str] = None
    expected_pick_time: Optional[str] = None
    insure_price: Optional[str] = None
    is_direct_delivery: Optional[str] = None
    is_finish_code_needed: Optional[str] = None
    is_insured: Optional[str] = None
    is_pickup_code_needed: Optional[str] = None
    poi_seq: Optional[str] = None
    service_code: Optional[str] = None

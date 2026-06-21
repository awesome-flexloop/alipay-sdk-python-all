#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportNpayOrderCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_product: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    driver_open_id: Optional[str] = None
    driver_user_id: Optional[str] = None
    out_order_no: Optional[str] = None
    sn: Optional[str] = None
    trip_info: Optional[str] = None

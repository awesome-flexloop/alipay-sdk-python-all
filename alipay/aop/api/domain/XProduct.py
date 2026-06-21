#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XProduct(AlipayModel):
    appoint_policy: Optional[str] = None
    booking_phone: Optional[str] = None
    capacity: Optional[str] = None
    quantity: Optional[str] = None
    reception_times: Optional[str] = None
    type_name: Optional[str] = None
    x_product_id: Optional[str] = None
    x_product_name: Optional[str] = None

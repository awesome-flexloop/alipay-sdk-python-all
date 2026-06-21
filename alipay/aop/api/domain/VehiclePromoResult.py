#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehiclePromoResult(AlipayModel):
    biz_time: Optional[str] = None
    discount_amount: Optional[str] = None
    order_no: Optional[str] = None
    request_no: Optional[str] = None

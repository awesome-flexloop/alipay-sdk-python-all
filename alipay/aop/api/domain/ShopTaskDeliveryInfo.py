#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopTaskDeliveryInfo(AlipayModel):
    delivery_status: Optional[str] = None
    logistics_name: Optional[str] = None
    way_bill_no: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsDeliveryUploadModel(AlipayModel):
    delivery_address: Optional[str] = None
    logistics_code: Optional[str] = None
    materials_count: Optional[str] = None
    production_order_no: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
    shop_order_no: Optional[str] = None
    tracking_number: Optional[str] = None

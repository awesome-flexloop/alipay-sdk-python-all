#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopDeliveryInfo(AlipayModel):
    delivery_status: Optional[str] = None
    delivery_time: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_name: Optional[str] = None
    materials_num: Optional[str] = None
    produce_finish_time: Optional[str] = None
    received_time: Optional[str] = None
    waybill_no: Optional[str] = None

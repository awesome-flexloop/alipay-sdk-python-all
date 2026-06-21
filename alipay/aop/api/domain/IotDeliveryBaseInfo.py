#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotDeliveryBaseInfo(AlipayModel):
    delivery_begin_time: Optional[str] = None
    delivery_end_time: Optional[str] = None
    delivery_name: Optional[str] = None
    device_file_id: Optional[str] = None
    device_file_url: Optional[str] = None
    exclude_shop_ids: Optional[str] = None
    include_shop_ids: Optional[str] = None
    trade_down_threshold: Optional[str] = None
    trade_upon_threshold: Optional[str] = None

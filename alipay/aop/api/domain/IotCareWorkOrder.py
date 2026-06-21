#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotCareWorkOrder(AlipayModel):
    device_category_name: Optional[str] = None
    new_device_sn: Optional[str] = None
    sn: Optional[str] = None
    worker_order_create_time: Optional[str] = None
    worker_order_end_time: Optional[str] = None
    worker_order_id: Optional[str] = None

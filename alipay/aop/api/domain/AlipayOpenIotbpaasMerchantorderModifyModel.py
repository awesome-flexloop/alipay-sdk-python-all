#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceOrderStatus import DeviceOrderStatus
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotbpaasMerchantorderModifyModel(AlipayModel):
    device_order_status_list: Optional[List[DeviceOrderStatus]] = None

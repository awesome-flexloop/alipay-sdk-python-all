#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiOrderinfoSyncModel(AlipayModel):
    channel_type: Optional[str] = None
    dispatcher_amount: Optional[str] = None
    order_id: Optional[str] = None
    request_time: Optional[str] = None
    status: Optional[str] = None
    sys_driver_id: Optional[str] = None

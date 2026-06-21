#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyDeviceEventSyncModel(AlipayModel):
    device_sn: Optional[str] = None
    event_time: Optional[str] = None
    event_type: Optional[str] = None
    latitude: Optional[str] = None
    location_time: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None

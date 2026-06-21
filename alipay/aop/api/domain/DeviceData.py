#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceData(AlipayModel):
    community_code: Optional[str] = None
    community_name: Optional[str] = None
    device_sn: Optional[str] = None
    device_source: Optional[str] = None
    device_status: Optional[str] = None
    device_type: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    nfc_card_id: Optional[str] = None
    point_code: Optional[str] = None
    point_name: Optional[str] = None
    response_time: Optional[str] = None

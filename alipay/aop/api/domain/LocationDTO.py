#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocationDTO(AlipayModel):
    city: Optional[str] = None
    imei: Optional[str] = None
    imsi: Optional[str] = None
    ip: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mac_addr: Optional[str] = None

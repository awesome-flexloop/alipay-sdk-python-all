#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleToken(AlipayModel):
    expires_in_timestamp: Optional[str] = None
    refresh_expires_in_timestamp: Optional[str] = None
    vehicle_access_token: Optional[str] = None
    vehicle_refresh_token: Optional[str] = None

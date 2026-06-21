#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FenceEvent import FenceEvent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceGeofenceSetModel(AlipayModel):
    fence_event: Optional[FenceEvent] = None
    operation_type: Optional[str] = None
    route_code: Optional[str] = None

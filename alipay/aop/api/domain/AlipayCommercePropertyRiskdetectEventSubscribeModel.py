#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetectEvent import DetectEvent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyRiskdetectEventSubscribeModel(AlipayModel):
    active_status: Optional[str] = None
    out_device_id: Optional[str] = None
    register_events: Optional[List[DetectEvent]] = None

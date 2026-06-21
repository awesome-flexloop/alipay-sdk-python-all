#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PositionPoint(AlipayModel):
    address: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    order_count: Optional[str] = None
    radius: Optional[str] = None
    tag: Optional[str] = None
    taxi_count: Optional[str] = None

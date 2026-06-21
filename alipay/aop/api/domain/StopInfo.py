#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StopInfo(AlipayModel):
    stop_airport: Optional[str] = None
    stop_airport_name: Optional[str] = None
    stop_city: Optional[str] = None
    stop_city_name: Optional[str] = None
    stop_time: Optional[str] = None

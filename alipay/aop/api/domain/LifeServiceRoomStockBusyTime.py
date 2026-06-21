#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeServiceRoomStockBusyTime(AlipayModel):
    busy_reason: Optional[str] = None
    busy_time_end: Optional[str] = None
    busy_time_start: Optional[str] = None

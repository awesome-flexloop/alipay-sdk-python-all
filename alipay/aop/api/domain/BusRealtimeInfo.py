#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusRealtimeInfo(AlipayModel):
    line_id: Optional[str] = None
    line_name: Optional[str] = None
    seconds_left: Optional[str] = None
    station_id: Optional[str] = None
    station_left: Optional[str] = None
    station_name: Optional[str] = None
    sub_status: Optional[str] = None
    sub_text: Optional[str] = None

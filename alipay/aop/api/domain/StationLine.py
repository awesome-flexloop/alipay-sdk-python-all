#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusRealtimeInfo import BusRealtimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StationLine(AlipayModel):
    buses: Optional[BusRealtimeInfo] = None
    end_stop: Optional[str] = None
    first_bus: Optional[str] = None
    interval: Optional[str] = None
    last_bus: Optional[str] = None
    line_detail_schema: Optional[str] = None
    line_id: Optional[str] = None
    line_name: Optional[str] = None
    real_time: Optional[str] = None
    start_stop: Optional[str] = None
    station_id: Optional[str] = None
    station_name: Optional[str] = None

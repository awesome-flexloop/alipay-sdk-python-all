#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusStation import BusStation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusStationScheduleDetail(AlipayModel):
    station: Optional[BusStation] = None
    station_time: Optional[str] = None
    type: Optional[str] = None

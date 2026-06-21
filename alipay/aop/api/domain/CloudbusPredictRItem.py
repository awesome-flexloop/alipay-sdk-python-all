#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CloudbusLocation import CloudbusLocation
from alipay.aop.api.domain.CloudbusStop import CloudbusStop
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusPredictRItem(AlipayModel):
    line_lon_lat: Optional[List[CloudbusLocation]] = None
    operation_time: Optional[str] = None
    route_volume: Optional[str] = None
    stops: Optional[List[CloudbusStop]] = None

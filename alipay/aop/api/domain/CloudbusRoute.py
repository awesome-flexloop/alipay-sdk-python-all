#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CloudbusLocation import CloudbusLocation
from alipay.aop.api.domain.CloudbusStop import CloudbusStop
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusRoute(AlipayModel):
    action: Optional[str] = None
    direction: Optional[str] = None
    line_id: Optional[str] = None
    line_lon_lat: Optional[List[CloudbusLocation]] = None
    line_name: Optional[str] = None
    operation_time: Optional[str] = None
    price: Optional[str] = None
    stops: Optional[List[CloudbusStop]] = None

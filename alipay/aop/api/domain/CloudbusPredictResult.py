#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CloudbusRouteRItem import CloudbusRouteRItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusPredictResult(AlipayModel):
    message: Optional[str] = None
    plan_id: Optional[str] = None
    progress: Optional[str] = None
    routes: Optional[List[CloudbusRouteRItem]] = None
    routes_decreased: Optional[List[CloudbusRouteRItem]] = None
    routes_increased: Optional[List[CloudbusRouteRItem]] = None
    status: Optional[str] = None

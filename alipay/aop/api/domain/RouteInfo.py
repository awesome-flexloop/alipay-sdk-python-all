#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RouteInfo(AlipayModel):
    attractions_count: Optional[str] = None
    distance: Optional[str] = None
    duration: Optional[str] = None
    route_id: Optional[str] = None
    route_type: Optional[str] = None
    title: Optional[str] = None
    view_point: Optional[str] = None
    view_point_image: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VehServiceItem import VehServiceItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehSearchItem(AlipayModel):
    address: Optional[str] = None
    biz_id: Optional[str] = None
    biz_scene: Optional[str] = None
    distance: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    poi_id: Optional[str] = None
    support_service_list: Optional[List[VehServiceItem]] = None
    surplus_parking_space: Optional[str] = None

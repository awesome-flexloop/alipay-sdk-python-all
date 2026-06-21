#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseCommunityBaseinfoSyncModel(AlipayModel):
    bus_code: Optional[str] = None
    bus_lat: Optional[str] = None
    bus_lng: Optional[str] = None
    bus_name: Optional[str] = None
    bus_radius: Optional[str] = None
    city_code: Optional[str] = None
    city_lat: Optional[str] = None
    city_lng: Optional[str] = None
    city_name: Optional[str] = None
    community_code: Optional[str] = None
    community_lat: Optional[str] = None
    community_lng: Optional[str] = None
    community_name: Optional[str] = None
    community_nong: Optional[str] = None
    community_street: Optional[str] = None
    community_tag: Optional[str] = None
    district_code: Optional[str] = None
    district_lat: Optional[str] = None
    district_lng: Optional[str] = None
    district_name: Optional[str] = None
    subway_stations: Optional[str] = None

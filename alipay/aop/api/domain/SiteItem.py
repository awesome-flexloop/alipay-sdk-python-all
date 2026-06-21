#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteItem(AlipayModel):
    lat_1: Optional[str] = None
    lat_2: Optional[str] = None
    lat_3: Optional[str] = None
    lat_4: Optional[str] = None
    lon_1: Optional[str] = None
    lon_2: Optional[str] = None
    lon_3: Optional[str] = None
    lon_4: Optional[str] = None
    name: Optional[str] = None
    s_lat: Optional[str] = None
    s_lon: Optional[str] = None
    score: Optional[str] = None
    site_id: Optional[str] = None

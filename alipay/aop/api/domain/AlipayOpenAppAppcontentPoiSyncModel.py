#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Attribute import Attribute
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppAppcontentPoiSyncModel(AlipayModel):
    address: Optional[str] = None
    alipay_url: Optional[str] = None
    amap_poi_id: Optional[str] = None
    attributes: Optional[List[Attribute]] = None
    biz_source: Optional[str] = None
    biz_unique_id: Optional[str] = None
    contact_name: Optional[str] = None
    contact_tele: Optional[str] = None
    latitude: Optional[str] = None
    logo: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    photos: Optional[str] = None

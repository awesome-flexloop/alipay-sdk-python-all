#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AddressPoi(AlipayModel):
    ad_code: Optional[str] = None
    county_code: Optional[str] = None
    lat: Optional[str] = None
    lon: Optional[str] = None
    name: Optional[str] = None
    poi_id: Optional[str] = None

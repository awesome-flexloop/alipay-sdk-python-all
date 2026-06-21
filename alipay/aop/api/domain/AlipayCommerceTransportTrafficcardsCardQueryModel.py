#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTrafficcardsCardQueryModel(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    scene: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None

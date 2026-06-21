#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PropertyAuthInfo(AlipayModel):
    area: Optional[str] = None
    city: Optional[str] = None
    community: Optional[str] = None
    data_id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    property: Optional[str] = None
    uid: Optional[str] = None

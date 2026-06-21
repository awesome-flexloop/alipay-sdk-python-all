#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class POIinfo(AlipayModel):
    address: Optional[str] = None
    businessarea: Optional[str] = None
    direction: Optional[str] = None
    distance: Optional[str] = None
    id: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    tel: Optional[str] = None
    type: Optional[str] = None

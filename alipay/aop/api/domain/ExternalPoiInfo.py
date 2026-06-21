#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExternalPoiInfo(AlipayModel):
    address: Optional[str] = None
    entity_id: Optional[str] = None
    entity_type: Optional[str] = None
    id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    memo: Optional[str] = None
    poi: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoiSyncData(AlipayModel):
    mini_app_id: Optional[str] = None
    poi_codes: Optional[str] = None
    type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PoiSyncData import PoiSyncData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniDataPoiSyncModel(AlipayModel):
    poi_data: Optional[PoiSyncData] = None

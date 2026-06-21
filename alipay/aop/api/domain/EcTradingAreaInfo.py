#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcLocationInfo import EcLocationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcTradingAreaInfo(AlipayModel):
    location_info: Optional[EcLocationInfo] = None
    trading_area_id: Optional[str] = None
    trading_area_name: Optional[str] = None

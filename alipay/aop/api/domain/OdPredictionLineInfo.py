#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StationInfo import StationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OdPredictionLineInfo(AlipayModel):
    action: Optional[str] = None
    direction: Optional[str] = None
    ext_param: Optional[str] = None
    line_id: Optional[str] = None
    line_name: Optional[str] = None
    price: Optional[str] = None
    service_time: Optional[str] = None
    station_list: Optional[List[StationInfo]] = None
    traffic_type: Optional[str] = None

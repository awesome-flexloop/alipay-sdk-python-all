#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RoboDowntimeInfo import RoboDowntimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportOnlinerideServiceareaNotifyModel(AlipayModel):
    action: Optional[str] = None
    city_id: Optional[str] = None
    reason: Optional[str] = None
    region_id: Optional[str] = None
    time_ranges: Optional[List[RoboDowntimeInfo]] = None

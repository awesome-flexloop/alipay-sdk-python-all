#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TransportTrip import TransportTrip
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkSchedulePlan(AlipayModel):
    ext_param: Optional[str] = None
    line_key: Optional[str] = None
    trip_chain: Optional[List[TransportTrip]] = None
    vehicle_id: Optional[str] = None

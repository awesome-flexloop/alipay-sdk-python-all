#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AirlineExtInfo(AlipayModel):
    arr_on_time: Optional[str] = None
    avg_arr_delay: Optional[str] = None
    avg_dep_delay: Optional[str] = None
    cancel_pt: Optional[str] = None
    charging_port: Optional[str] = None
    covered_bridge: Optional[str] = None
    dep_on_time: Optional[str] = None
    tv: Optional[str] = None
    wifi: Optional[str] = None

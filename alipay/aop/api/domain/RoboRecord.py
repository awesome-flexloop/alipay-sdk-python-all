#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboRecord(AlipayModel):
    arrive_dest_time: Optional[str] = None
    begin_charge_time: Optional[str] = None
    driver_reach_time: Optional[str] = None
    driver_server_time: Optional[str] = None

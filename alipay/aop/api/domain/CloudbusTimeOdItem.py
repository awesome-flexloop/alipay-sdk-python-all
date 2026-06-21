#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusTimeOdItem(AlipayModel):
    bus_od: Optional[str] = None
    od: Optional[str] = None
    time: Optional[str] = None
    week_od: Optional[str] = None
    work_od: Optional[str] = None

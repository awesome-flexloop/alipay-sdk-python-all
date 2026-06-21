#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleShiftItem(AlipayModel):
    chain_num: Optional[str] = None
    day_num: Optional[str] = None
    line_id: Optional[str] = None
    vehicle_id: Optional[str] = None
    vir_employ_id: Optional[str] = None

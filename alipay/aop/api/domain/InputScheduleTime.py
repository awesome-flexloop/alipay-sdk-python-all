#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputScheduleTime(AlipayModel):
    capacity: Optional[str] = None
    direction: Optional[str] = None
    exp_trip_cnt: Optional[str] = None
    ext_param: Optional[str] = None
    line_id: Optional[str] = None

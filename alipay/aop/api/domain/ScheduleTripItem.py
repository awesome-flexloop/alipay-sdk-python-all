#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleTripItem(AlipayModel):
    direction: Optional[str] = None
    line_id: Optional[str] = None
    run_time: Optional[str] = None
    time_period: Optional[str] = None

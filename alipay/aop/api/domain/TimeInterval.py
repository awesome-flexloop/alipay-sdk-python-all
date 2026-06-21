#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeInterval(AlipayModel):
    end_time: Optional[str] = None
    ext_param: Optional[str] = None
    max_time_interval: Optional[str] = None
    min_time_interval: Optional[str] = None
    start_time: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkPatternDetail(AlipayModel):
    end_time: Optional[str] = None
    ext_param: Optional[str] = None
    service_trip_count: Optional[str] = None
    start_time: Optional[str] = None

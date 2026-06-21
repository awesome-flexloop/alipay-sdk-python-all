#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SingleTripDurationQueryOpenapiResult(AlipayModel):
    direction: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    line_id: Optional[str] = None
    line_key: Optional[str] = None
    single_trip_duration: Optional[str] = None
    start_time: Optional[str] = None

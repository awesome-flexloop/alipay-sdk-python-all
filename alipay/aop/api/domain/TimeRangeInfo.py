#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EndTimeInfo import EndTimeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeRangeInfo(AlipayModel):
    begin_time: Optional[str] = None
    end_time_info: Optional[EndTimeInfo] = None

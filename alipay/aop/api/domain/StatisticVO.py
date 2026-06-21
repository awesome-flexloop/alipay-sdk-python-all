#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StatisticVO(AlipayModel):
    abnormal: Optional[str] = None
    end_time: Optional[str] = None
    indicator: Optional[str] = None
    range_type: Optional[str] = None
    start_time: Optional[str] = None
    sub_indicator: Optional[str] = None
    value: Optional[str] = None

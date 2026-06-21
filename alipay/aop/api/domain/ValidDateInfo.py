#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PeriodInfo import PeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ValidDateInfo(AlipayModel):
    end_time: Optional[str] = None
    relative_time: Optional[PeriodInfo] = None
    start_time: Optional[str] = None
    time_mode: Optional[str] = None

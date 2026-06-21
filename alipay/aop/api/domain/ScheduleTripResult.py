#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScheduleTripItem import ScheduleTripItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleTripResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[List[ScheduleTripItem]] = None
    message: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Fence import Fence
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HeatMapData(AlipayModel):
    city_code: Optional[str] = None
    end_time: Optional[str] = None
    fences: Optional[List[Fence]] = None
    start_time: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HoloInsightDataResultValue import HoloInsightDataResultValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HoloInsightDataQueryResult(AlipayModel):
    headers: Optional[str] = None
    metric: Optional[str] = None
    tags: Optional[str] = None
    values: Optional[List[HoloInsightDataResultValue]] = None

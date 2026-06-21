#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HoloInsightDataQueryFilter import HoloInsightDataQueryFilter
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudHoloinsightMicroappMetricQueryModel(AlipayModel):
    aggregator: Optional[str] = None
    downsample: Optional[str] = None
    end: Optional[str] = None
    fillpolicy: Optional[str] = None
    filters: Optional[List[HoloInsightDataQueryFilter]] = None
    groupby: Optional[str] = None
    metric: Optional[str] = None
    start: Optional[str] = None

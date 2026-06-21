#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceTrendsMetric(AlipayModel):
    aggr_day: Optional[str] = None
    data_dt: Optional[str] = None
    service_pv: Optional[str] = None
    service_uv: Optional[str] = None

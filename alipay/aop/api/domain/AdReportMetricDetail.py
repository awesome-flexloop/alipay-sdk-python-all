#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdReportMetricDetail(AlipayModel):
    memo: Optional[str] = None
    metric_code: Optional[str] = None
    metric_name: Optional[str] = None
    metric_num: Optional[str] = None
    metric_type: Optional[str] = None

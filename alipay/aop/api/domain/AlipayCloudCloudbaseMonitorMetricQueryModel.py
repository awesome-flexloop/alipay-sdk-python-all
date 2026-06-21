#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MonitorFilter import MonitorFilter
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseMonitorMetricQueryModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    down_sample: Optional[str] = None
    end: Optional[str] = None
    fill_policy: Optional[str] = None
    filter_type: Optional[str] = None
    metric: Optional[str] = None
    monitor_filter: Optional[MonitorFilter] = None
    product: Optional[str] = None
    start: Optional[str] = None

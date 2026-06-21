#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IdeployForecastData(AlipayModel):
    business_type: Optional[str] = None
    channel: Optional[str] = None
    end_time: Optional[str] = None
    period_interval: Optional[str] = None
    predict_result_value: Optional[str] = None
    scheme_guid: Optional[str] = None
    scheme_name: Optional[str] = None
    skill_group: Optional[str] = None
    start_time: Optional[str] = None

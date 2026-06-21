#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiAnalysisCommonRequest(AlipayModel):
    channel_type: Optional[str] = None
    compare_type: Optional[str] = None
    end_date: Optional[str] = None
    multi_app_id: Optional[str] = None
    start_date: Optional[str] = None
    time_granularity: Optional[str] = None

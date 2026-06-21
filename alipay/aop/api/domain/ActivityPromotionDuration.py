#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityTimeRange import ActivityTimeRange
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityPromotionDuration(AlipayModel):
    allowed_days: Optional[str] = None
    allowed_times: Optional[List[ActivityTimeRange]] = None
    limit_type: Optional[str] = None

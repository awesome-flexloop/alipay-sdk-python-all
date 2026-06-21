#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityUserUsageLimitInfo(AlipayModel):
    limit_count: Optional[str] = None
    limit_type: Optional[str] = None
    usage_rule_type: Optional[str] = None
    usage_time_type: Optional[str] = None

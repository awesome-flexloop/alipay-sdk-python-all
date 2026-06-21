#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FrequencyRuleDetail(AlipayModel):
    frequency_duration: Optional[str] = None
    frequency_type: Optional[str] = None
    total_times: Optional[str] = None
    used_times: Optional[str] = None

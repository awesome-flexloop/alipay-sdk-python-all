#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Recurring(AlipayModel):
    interval: Optional[str] = None
    interval_count: Optional[str] = None
    trial_period_days: Optional[str] = None
    usage_type: Optional[str] = None

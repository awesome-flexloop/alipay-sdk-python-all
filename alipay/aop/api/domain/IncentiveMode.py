#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IncentiveMode(AlipayModel):
    finish_num: Optional[str] = None
    per_incentive_point: Optional[str] = None
    per_week_check_times: Optional[str] = None
    total_num: Optional[str] = None

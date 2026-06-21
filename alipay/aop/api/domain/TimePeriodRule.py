#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimePeriodRule(AlipayModel):
    end_time: Optional[str] = None
    rule_info: Optional[str] = None
    rule_type: Optional[str] = None
    start_time: Optional[str] = None

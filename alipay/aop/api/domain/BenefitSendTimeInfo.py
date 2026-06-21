#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitSendTimeInfo(AlipayModel):
    cycle_period_type: Optional[str] = None
    cycle_period_value: Optional[str] = None
    send_begin_time: Optional[str] = None
    send_end_time: Optional[str] = None
    sub_cycle_period_type: Optional[str] = None
    sub_cycle_period_value: Optional[str] = None

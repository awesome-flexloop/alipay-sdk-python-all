#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeValidPeriod(AlipayModel):
    active_min: Optional[str] = None
    active_mins: Optional[str] = None
    active_time: Optional[str] = None
    end_min: Optional[str] = None
    end_mins: Optional[str] = None
    end_time: Optional[str] = None
    period_type: Optional[str] = None

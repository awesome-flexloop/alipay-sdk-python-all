#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmCarOwnerEvaluateInfo(AlipayModel):
    investment_rate: Optional[str] = None
    on_time_rate: Optional[str] = None
    positive_feedback_rate: Optional[str] = None

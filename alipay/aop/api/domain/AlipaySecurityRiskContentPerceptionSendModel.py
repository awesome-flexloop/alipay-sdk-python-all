#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskContentPerceptionSendModel(AlipayModel):
    business_time: Optional[str] = None
    create_time: Optional[str] = None
    duration: Optional[str] = None
    metric: Optional[str] = None
    value: Optional[str] = None

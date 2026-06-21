#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitValidPeriodDTO(AlipayModel):
    active_seconds_after_receive: Optional[str] = None
    active_time: Optional[str] = None
    end_time: Optional[str] = None
    expire_seconds_after_receive: Optional[str] = None
    type: Optional[str] = None

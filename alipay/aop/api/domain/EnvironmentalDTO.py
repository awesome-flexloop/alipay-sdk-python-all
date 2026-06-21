#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnvironmentalDTO(AlipayModel):
    energy_amount: Optional[str] = None
    environmental: Optional[str] = None
    failure_code: Optional[str] = None
    failure_reason: Optional[str] = None
    status: Optional[str] = None

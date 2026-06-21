#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MeterOpenModel(AlipayModel):
    avg_speed: Optional[str] = None
    calorie: Optional[str] = None
    distance: Optional[str] = None
    duration: Optional[str] = None
    rep: Optional[str] = None
    set: Optional[str] = None
    type: Optional[str] = None

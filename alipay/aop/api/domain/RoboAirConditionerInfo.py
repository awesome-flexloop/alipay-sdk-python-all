#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboAirConditionerInfo(AlipayModel):
    air_ability: Optional[str] = None
    max_temperature: Optional[str] = None
    min_temperature: Optional[str] = None
    open_status: Optional[str] = None
    temperature: Optional[str] = None

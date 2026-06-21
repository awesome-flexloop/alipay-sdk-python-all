#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RoboCurrentLevel import RoboCurrentLevel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboSeatHeatingInfo(AlipayModel):
    current_level: Optional[RoboCurrentLevel] = None
    heating_ability: Optional[str] = None

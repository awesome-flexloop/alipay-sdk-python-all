#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommandContent(AlipayModel):
    energy_save_mode: Optional[str] = None
    power_switch: Optional[str] = None
    target_temperature: Optional[str] = None
    wind_speed: Optional[str] = None
    work_mode: Optional[str] = None

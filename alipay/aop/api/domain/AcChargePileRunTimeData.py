#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AcChargePileRunTimeData(AlipayModel):
    adjust_down: Optional[str] = None
    adjust_up: Optional[str] = None
    cumulative_power: Optional[str] = None
    current_a: Optional[str] = None
    current_b: Optional[str] = None
    current_c: Optional[str] = None
    out_entity_id: Optional[str] = None
    power: Optional[str] = None
    pwm_duty_cycle: Optional[str] = None
    voltage_a: Optional[str] = None
    voltage_b: Optional[str] = None
    voltage_c: Optional[str] = None

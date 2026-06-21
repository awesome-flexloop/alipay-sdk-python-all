#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DcChargePileRunTimeData(AlipayModel):
    adjust_down: Optional[str] = None
    adjust_up: Optional[str] = None
    cumulative_power: Optional[str] = None
    output_current: Optional[str] = None
    output_voltage: Optional[str] = None
    power: Optional[str] = None
    remain_time: Optional[str] = None
    request_current: Optional[str] = None
    request_voltage: Optional[str] = None
    vehicle_soc_values: Optional[str] = None
    vin_code: Optional[str] = None

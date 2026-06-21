#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrustStationInfo(AlipayModel):
    construction: Optional[str] = None
    demand_load_max: Optional[str] = None
    electric_account: Optional[str] = None
    peak_shaving_load_max: Optional[str] = None
    service_tel: Optional[str] = None
    transformer_load_max: Optional[str] = None
    transformer_load_min: Optional[str] = None
    valley_filling_load_max: Optional[str] = None
    voltage_level: Optional[str] = None

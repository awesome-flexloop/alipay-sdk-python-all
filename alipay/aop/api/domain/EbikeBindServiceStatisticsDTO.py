#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EbikeBindServiceStatisticsDTO(AlipayModel):
    age_flag: Optional[str] = None
    bind_user_cnt: Optional[str] = None
    charge_uv: Optional[str] = None
    exchange_uv: Optional[str] = None
    green_energy_uv: Optional[str] = None
    occupation: Optional[str] = None
    rent_car_uv: Optional[str] = None
    scene_vst_uv: Optional[str] = None
    service_uv: Optional[str] = None
    user_gender: Optional[str] = None

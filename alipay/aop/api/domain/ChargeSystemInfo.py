#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargeSystemInfo(AlipayModel):
    ac_pile_num: Optional[str] = None
    dc_pile_num: Optional[str] = None
    electric_meter_no: Optional[str] = None
    orderable: Optional[str] = None
    park_num: Optional[str] = None
    system_category: Optional[str] = None
    total_rated_power: Optional[str] = None
    use_type: Optional[str] = None
    voltag_level: Optional[str] = None

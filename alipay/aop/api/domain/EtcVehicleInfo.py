#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcVehicleInfo(AlipayModel):
    engine_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    vi_ac: Optional[str] = None
    vi_grant_date: Optional[str] = None
    vi_gross_mass: Optional[str] = None
    vi_height: Optional[str] = None
    vi_length: Optional[str] = None
    vi_model_name: Optional[str] = None
    vi_owner_name: Optional[str] = None
    vi_register_date: Optional[str] = None
    vi_type: Optional[str] = None
    vi_use_type: Optional[str] = None
    vi_vin: Optional[str] = None
    vi_width: Optional[str] = None

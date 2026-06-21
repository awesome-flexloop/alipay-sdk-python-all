#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShareAirline(AlipayModel):
    ac_code: Optional[str] = None
    ac_name: Optional[str] = None
    flight_no: Optional[str] = None
    plane_model: Optional[str] = None
    plane_model_size: Optional[str] = None

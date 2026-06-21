#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarVehicleInfoQueryModel(AlipayModel):
    plate_no: Optional[str] = None
    vi_id: Optional[str] = None

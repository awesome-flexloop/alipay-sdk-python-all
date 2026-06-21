#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVehicleInfo(AlipayModel):
    license_plate_no: Optional[str] = None
    memo: Optional[str] = None
    shift_no: Optional[str] = None

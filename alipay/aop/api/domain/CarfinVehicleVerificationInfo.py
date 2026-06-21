#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarfinVehicleVerificationInfo(AlipayModel):
    vehicle_self_flag: Optional[str] = None

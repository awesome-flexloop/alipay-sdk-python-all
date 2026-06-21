#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParkingChargeInfo(AlipayModel):
    charge_fee: Optional[str] = None
    charge_node: Optional[str] = None
    charge_time: Optional[str] = None

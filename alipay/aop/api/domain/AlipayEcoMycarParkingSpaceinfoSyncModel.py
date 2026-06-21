#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingSpaceinfoSyncModel(AlipayModel):
    free_charging_pile: Optional[str] = None
    free_parking_space: Optional[str] = None
    parking_id: Optional[str] = None
    parking_space_status: Optional[str] = None

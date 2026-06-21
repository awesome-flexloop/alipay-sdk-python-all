#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentHouseEquipmentVO(AlipayModel):
    customize: Optional[str] = None
    equipment: Optional[str] = None
    size: Optional[str] = None

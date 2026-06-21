#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EquipmentBindInfo(AlipayModel):
    equipment_id: Optional[str] = None
    is_bind_shop: Optional[str] = None

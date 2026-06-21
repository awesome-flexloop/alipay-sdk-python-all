#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EquipmentAuthRemoveQueryBypageDTO(AlipayModel):
    device_id: Optional[str] = None
    unbind_time: Optional[str] = None

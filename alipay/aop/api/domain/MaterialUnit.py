#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaterialUnit(AlipayModel):
    key: Optional[str] = None
    material: Optional[str] = None
    material_instance_id: Optional[str] = None
    play_frequency: Optional[str] = None
    play_time: Optional[str] = None
    type: Optional[str] = None

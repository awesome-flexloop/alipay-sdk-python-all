#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WelfareForestEntityDTO(AlipayModel):
    desc: Optional[str] = None
    display_info: Optional[str] = None
    icon: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    solid_water_value: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
    tree_name: Optional[str] = None
    type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceServiceBaseVO(AlipayModel):
    alias_name: Optional[str] = None
    icon: Optional[str] = None
    node_type: Optional[str] = None
    product_name: Optional[str] = None
    status: Optional[str] = None
    xp_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SecurityScene(AlipayModel):
    access_channel: Optional[str] = None
    ctu_params: Optional[str] = None
    product_name: Optional[str] = None
    product_node: Optional[str] = None
    security_scene_params: Optional[str] = None
    system_name: Optional[str] = None
    total_fee: Optional[str] = None

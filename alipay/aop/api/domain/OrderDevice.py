#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDevice(AlipayModel):
    device_sn: Optional[str] = None
    install_actual_photo: Optional[str] = None
    install_mode: Optional[str] = None
    install_scene_photo: Optional[str] = None
    is_install_router: Optional[str] = None
    screen_size: Optional[str] = None
    supplier_sn: Optional[str] = None

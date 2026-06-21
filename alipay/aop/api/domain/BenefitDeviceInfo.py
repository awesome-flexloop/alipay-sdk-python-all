#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitDeviceInfo(AlipayModel):
    apd_id: Optional[str] = None
    app_version: Optional[str] = None
    mobile_brand: Optional[str] = None
    mobile_model: Optional[str] = None
    os_type: Optional[str] = None
    screen_height: Optional[str] = None
    screen_width: Optional[str] = None
    system_type: Optional[str] = None
    system_version: Optional[str] = None
    utd_id: Optional[str] = None

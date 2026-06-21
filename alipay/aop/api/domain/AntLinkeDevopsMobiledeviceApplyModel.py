#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntLinkeDevopsMobiledeviceApplyModel(AlipayModel):
    device_id: Optional[str] = None
    model: Optional[str] = None
    region: Optional[str] = None
    take_time: Optional[str] = None

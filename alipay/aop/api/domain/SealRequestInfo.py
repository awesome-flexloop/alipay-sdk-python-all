#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SealRequestInfo(AlipayModel):
    axis_x: Optional[str] = None
    axis_y: Optional[str] = None
    location_type: Optional[str] = None
    rotate_angle: Optional[str] = None
    seal_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboAnimation(AlipayModel):
    animation_id: Optional[str] = None
    animation_url: Optional[str] = None
    example_image_url: Optional[str] = None
    sort: Optional[str] = None

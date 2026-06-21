#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GreenAction(AlipayModel):
    biz_value: Optional[str] = None
    second_scene: Optional[str] = None

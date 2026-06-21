#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboWelcomeLightInfo(AlipayModel):
    light_ability: Optional[str] = None
    light_color: Optional[str] = None

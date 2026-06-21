#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboFrontLightInfo(AlipayModel):
    current_type: Optional[str] = None
    gif_in: Optional[str] = None
    gif_out: Optional[str] = None
    light_ability: Optional[str] = None
    light_version: Optional[str] = None
    remain_modify_num: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BotBizInfo(AlipayModel):
    actual_city_code: Optional[str] = None
    actual_city_name: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    scene: Optional[str] = None

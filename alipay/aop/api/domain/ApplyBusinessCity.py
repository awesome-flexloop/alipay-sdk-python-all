#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyBusinessCity(AlipayModel):
    area_code: Optional[str] = None
    city_level: Optional[str] = None

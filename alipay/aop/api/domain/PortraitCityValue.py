#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortraitCityValue(AlipayModel):
    area_code: Optional[str] = None
    num: Optional[str] = None
    portrait_value: Optional[str] = None

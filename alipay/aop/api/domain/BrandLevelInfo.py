#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandLevelInfo(AlipayModel):
    brand_code: Optional[str] = None
    brand_level: Optional[str] = None
    brand_name: Optional[str] = None

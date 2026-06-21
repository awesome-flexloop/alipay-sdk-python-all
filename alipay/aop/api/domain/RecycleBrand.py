#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleBrand(AlipayModel):
    brand_code: Optional[str] = None
    brand_name: Optional[str] = None
    brand_url: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StructureBrandInfo(AlipayModel):
    brand_en_name: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None

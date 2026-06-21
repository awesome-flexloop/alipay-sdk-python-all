#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpuInfo(AlipayModel):
    brand: Optional[str] = None
    category: Optional[str] = None
    count: Optional[str] = None
    icon: Optional[str] = None
    price: Optional[str] = None
    provider: Optional[str] = None
    spu_id: Optional[str] = None

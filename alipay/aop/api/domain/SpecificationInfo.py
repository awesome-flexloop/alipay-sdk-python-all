#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecificationInfo(AlipayModel):
    id: Optional[str] = None
    inventory: Optional[str] = None
    name: Optional[str] = None
    price: Optional[str] = None
    sku_id: Optional[str] = None

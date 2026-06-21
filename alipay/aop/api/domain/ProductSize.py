#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductSize(AlipayModel):
    product_deep: Optional[str] = None
    product_height: Optional[str] = None
    product_width: Optional[str] = None

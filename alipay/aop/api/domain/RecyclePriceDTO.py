#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecyclePriceDTO(AlipayModel):
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    sale_price: Optional[str] = None

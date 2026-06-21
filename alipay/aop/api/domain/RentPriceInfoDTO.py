#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPriceInfoDTO(AlipayModel):
    discounted_price: Optional[str] = None
    order_price: Optional[str] = None

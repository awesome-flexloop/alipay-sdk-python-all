#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderPriceInfoDTO(AlipayModel):
    additional_price: Optional[str] = None
    buyout_price: Optional[str] = None
    deposit_price: Optional[str] = None
    freight: Optional[str] = None
    order_price: Optional[str] = None

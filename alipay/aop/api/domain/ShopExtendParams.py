#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopExtendParams(AlipayModel):
    categories: Optional[str] = None
    original_delivery_fee: Optional[Amount] = None
    sales_volume: Optional[str] = None
    sales_volume_period: Optional[str] = None
    visibility: Optional[str] = None

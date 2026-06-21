#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecyclePriceDTO import RecyclePriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSkuCustomPriceDTO(AlipayModel):
    price_code: Optional[str] = None
    price_value: Optional[RecyclePriceDTO] = None

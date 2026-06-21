#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSkuCustomPriceDTO import RecycleSkuCustomPriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSkuPriceExtDTO(AlipayModel):
    custom_prices: Optional[List[RecycleSkuCustomPriceDTO]] = None

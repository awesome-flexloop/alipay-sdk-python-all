#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleDeliveryPriceDTO import RecycleDeliveryPriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleDeliveryConfigDTO(AlipayModel):
    delivery_price: Optional[RecycleDeliveryPriceDTO] = None
    province_code: Optional[str] = None

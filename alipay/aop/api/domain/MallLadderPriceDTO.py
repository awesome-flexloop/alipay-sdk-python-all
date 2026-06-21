#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallLadderPriceDTO(AlipayModel):
    goods_quotation_id: Optional[str] = None
    minimum_purchase_quantity: Optional[str] = None
    unit_price: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePetinsureEffectModel(AlipayModel):
    biz_id: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    item_sale_price: Optional[str] = None
    pet_id: Optional[str] = None
    quote_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None

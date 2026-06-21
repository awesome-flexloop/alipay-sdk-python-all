#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardPriceRequestItem(AlipayModel):
    base_price_cent: Optional[str] = None
    card_type: Optional[str] = None
    default_promo_price_cent: Optional[str] = None
    high_price_cent: Optional[str] = None
    last_promo_price: Optional[str] = None
    lower_price_cent: Optional[str] = None
    pricing: Optional[str] = None
    visible: Optional[str] = None

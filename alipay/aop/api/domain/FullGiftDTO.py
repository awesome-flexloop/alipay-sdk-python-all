#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FullGiftDTO(AlipayModel):
    gift_amount: Optional[str] = None
    gift_min_consumption: Optional[str] = None
    gift_nums: Optional[str] = None
    gift_sku_id: Optional[str] = None
    min_consumption: Optional[str] = None
    min_nums: Optional[str] = None
    promotion_sku_id: Optional[str] = None

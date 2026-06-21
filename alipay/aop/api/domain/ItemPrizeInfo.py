#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemPrizeInfo(AlipayModel):
    item_can_exchange: Optional[str] = None
    item_code: Optional[str] = None
    item_icon_url: Optional[str] = None
    item_name: Optional[str] = None
    item_price: Optional[str] = None
    point_amount: Optional[str] = None

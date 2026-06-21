#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlbumPriceInfo(AlipayModel):
    actual_price: Optional[str] = None
    item_id: Optional[str] = None
    price: Optional[str] = None
    sell_type: Optional[str] = None

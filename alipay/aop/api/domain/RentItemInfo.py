#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentItemInfo(AlipayModel):
    item_cnt: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    real_sale_price: Optional[str] = None
    sale_price: Optional[str] = None
    sku_id: Optional[str] = None

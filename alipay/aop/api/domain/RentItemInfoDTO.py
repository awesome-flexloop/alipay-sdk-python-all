#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentItemInfoDTO(AlipayModel):
    goods_category: Optional[str] = None
    goods_name: Optional[str] = None
    item_cnt: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    sale_price: Optional[str] = None

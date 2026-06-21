#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResaleOrderItemVO(AlipayModel):
    item_id: Optional[str] = None
    item_price: Optional[str] = None
    item_quantity: Optional[str] = None
    out_item_id: Optional[str] = None
    out_item_name: Optional[str] = None
    out_sku_id: Optional[str] = None

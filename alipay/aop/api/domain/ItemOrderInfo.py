#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemOrderInfo(AlipayModel):
    ext_info: Optional[List[OrderExtInfo]] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    unit: Optional[str] = None
    unit_price: Optional[str] = None

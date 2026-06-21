#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemStockUpdateByIsvItemIdParam(AlipayModel):
    end_time: Optional[str] = None
    isv_item_id: Optional[str] = None
    start_time: Optional[str] = None
    stock: Optional[str] = None

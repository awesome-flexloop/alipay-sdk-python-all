#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SideItemBean(AlipayModel):
    item_id: Optional[str] = None
    name: Optional[str] = None
    price: Optional[str] = None
    shop_id: Optional[str] = None
    sku_id: Optional[str] = None
    sort: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishGroupDetailSimplifyInfo(AlipayModel):
    add_price: Optional[str] = None
    detail_count: Optional[str] = None
    out_dish_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    rule: Optional[str] = None
    sort: Optional[str] = None

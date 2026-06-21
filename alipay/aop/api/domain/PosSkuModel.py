#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosSkuModel(AlipayModel):
    box_price: Optional[str] = None
    sell_price: Optional[str] = None
    sku_id: Optional[str] = None
    sku_sort: Optional[str] = None
    spec_code_01: Optional[str] = None
    spec_name_01: Optional[str] = None
    status: Optional[str] = None

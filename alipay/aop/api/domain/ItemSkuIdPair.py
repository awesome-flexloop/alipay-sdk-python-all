#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemSkuIdPair(AlipayModel):
    out_sku_id: Optional[str] = None
    sku_id: Optional[str] = None

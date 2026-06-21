#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthServiceSku(AlipayModel):
    merchant_item_sku_bar_code: Optional[str] = None
    sku_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundItemVO(AlipayModel):
    amount_item: Optional[str] = None
    app_item_code: Optional[str] = None
    item_name: Optional[str] = None
    price_original: Optional[str] = None
    price_sale: Optional[str] = None
    quantity_item: Optional[str] = None
    sku_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Singltem(AlipayModel):
    biz_item_id: Optional[str] = None
    brand: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    item_name: Optional[str] = None
    item_redirect_url: Optional[str] = None
    item_url: Optional[str] = None
    original_price: Optional[str] = None
    partner_id: Optional[str] = None
    price: Optional[str] = None
    remain_stock: Optional[str] = None
    total_stock: Optional[str] = None

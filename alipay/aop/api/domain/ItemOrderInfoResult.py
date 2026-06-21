#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemOrderInfoResult(AlipayModel):
    image_url: Optional[str] = None
    item_name: Optional[str] = None
    merchant_item_link_page: Optional[str] = None
    quantity: Optional[str] = None
    unit_price: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderItemDetail(AlipayModel):
    item_id: Optional[str] = None
    item_title: Optional[str] = None
    number: Optional[str] = None
    sku_id: Optional[str] = None

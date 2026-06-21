#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDetail(AlipayModel):
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    price: Optional[str] = None
    quantity: Optional[str] = None

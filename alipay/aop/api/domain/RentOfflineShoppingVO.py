#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOfflineShoppingVO(AlipayModel):
    relate_rent_order_id: Optional[str] = None
    relate_shopping_order_id: Optional[str] = None

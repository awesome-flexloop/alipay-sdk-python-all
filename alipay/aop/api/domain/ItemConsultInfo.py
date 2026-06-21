#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemConsultInfo(AlipayModel):
    item_id: Optional[str] = None
    promo_amount: Optional[str] = None
    promo_count: Optional[str] = None

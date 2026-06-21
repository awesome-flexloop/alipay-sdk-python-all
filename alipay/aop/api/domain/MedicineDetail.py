#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicineDetail(AlipayModel):
    description: Optional[str] = None
    discount_price: Optional[str] = None
    id: Optional[str] = None
    image: Optional[str] = None
    name: Optional[str] = None
    original_price: Optional[str] = None

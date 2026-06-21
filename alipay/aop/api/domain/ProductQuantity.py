#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductQuantity(AlipayModel):
    quantity: Optional[str] = None
    unit_type: Optional[str] = None

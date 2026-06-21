#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItermInfo(AlipayModel):
    error_message: Optional[str] = None
    is_for_sale: Optional[str] = None
    item_code: Optional[str] = None
    mark_price: Optional[str] = None
    success: Optional[str] = None
    supplier_price: Optional[str] = None

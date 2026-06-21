#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceProductInfo(AlipayModel):
    product_desc: Optional[str] = None
    product_id: Optional[str] = None
    product_name: Optional[str] = None
    product_type: Optional[str] = None

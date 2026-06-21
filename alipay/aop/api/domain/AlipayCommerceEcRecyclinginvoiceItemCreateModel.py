#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceItemCreateModel(AlipayModel):
    item_name: Optional[str] = None
    item_spec: Optional[str] = None
    item_unit: Optional[str] = None
    out_item_id: Optional[str] = None
    product_id: Optional[str] = None
    tax_code: Optional[str] = None
    tax_no: Optional[str] = None

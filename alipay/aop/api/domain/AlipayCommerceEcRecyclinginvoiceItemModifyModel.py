#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceItemModifyModel(AlipayModel):
    company_item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_spec: Optional[str] = None
    item_unit: Optional[str] = None
    product_id: Optional[str] = None
    tax_no: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecyclinginvoiceOrderCreateItem import RecyclinginvoiceOrderCreateItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceOrderCreateModel(AlipayModel):
    company_clerk_id: Optional[str] = None
    company_supplier_id: Optional[str] = None
    memo: Optional[str] = None
    order_item_list: Optional[List[RecyclinginvoiceOrderCreateItem]] = None
    outer_order_id: Optional[str] = None
    personal_tax_project: Optional[str] = None
    product_id: Optional[str] = None
    proxy_seller_cert_no: Optional[str] = None
    tax_no: Optional[str] = None

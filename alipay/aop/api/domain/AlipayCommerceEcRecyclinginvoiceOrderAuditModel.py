#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecyclinginvoiceOrderAuditItem import RecyclinginvoiceOrderAuditItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceOrderAuditModel(AlipayModel):
    memo: Optional[str] = None
    order_id: Optional[str] = None
    order_item_list: Optional[List[RecyclinginvoiceOrderAuditItem]] = None
    product_id: Optional[str] = None
    tax_no: Optional[str] = None

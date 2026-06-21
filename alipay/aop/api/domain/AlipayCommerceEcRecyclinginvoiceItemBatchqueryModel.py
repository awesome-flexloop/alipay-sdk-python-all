#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceItemBatchqueryModel(AlipayModel):
    company_item_id: Optional[str] = None
    item_name: Optional[str] = None
    out_item_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    tax_code: Optional[str] = None
    tax_no: Optional[str] = None

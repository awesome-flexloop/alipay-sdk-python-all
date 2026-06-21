#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceOrderInfo(AlipayModel):
    article_code: Optional[str] = None
    article_fee: Optional[str] = None
    article_id: Optional[str] = None
    article_name: Optional[str] = None
    buy_date: Optional[str] = None
    end_date: Optional[str] = None
    ext_json: Optional[str] = None
    fact_total_fee: Optional[str] = None
    invoice_kind: Optional[str] = None
    item_code: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    provider_key: Optional[str] = None
    start_date: Optional[str] = None
    tax_feature: Optional[str] = None

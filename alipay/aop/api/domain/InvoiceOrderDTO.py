#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceOrderDTO(AlipayModel):
    article_code: Optional[str] = None
    article_fee: Optional[str] = None
    article_id: Optional[str] = None
    article_name: Optional[str] = None
    buy_date: Optional[str] = None
    ext_json: Optional[str] = None
    fact_total_fee: Optional[str] = None
    item_code: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StoreQuotation(AlipayModel):
    comment_num: Optional[str] = None
    comment_tag: Optional[str] = None
    distance: Optional[str] = None
    isv_discount_amount: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    quote_id: Optional[str] = None
    service_score: Optional[str] = None
    special_services: Optional[str] = None
    store_code: Optional[str] = None
    store_name: Optional[str] = None
    supplier_name: Optional[str] = None
    total_amount: Optional[str] = None
    unit_amount: Optional[str] = None

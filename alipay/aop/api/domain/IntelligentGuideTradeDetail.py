#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntelligentGuideTradeDetail(AlipayModel):
    card_type: Optional[str] = None
    customer_source: Optional[str] = None
    customer_type: Optional[str] = None
    date: Optional[str] = None
    fifth_recommendation: Optional[str] = None
    first_category: Optional[str] = None
    first_recommendation: Optional[str] = None
    fourth_recommendation: Optional[str] = None
    guide_record_id: Optional[str] = None
    item_name: Optional[str] = None
    mobile: Optional[str] = None
    original_price: Optional[str] = None
    payment_type: Optional[str] = None
    price: Optional[str] = None
    second_category: Optional[str] = None
    second_recommendation: Optional[str] = None
    service_staff: Optional[str] = None
    third_recommendation: Optional[str] = None

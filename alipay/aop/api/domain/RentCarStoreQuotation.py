#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentCarOrderFeeInfo import RentCarOrderFeeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarStoreQuotation(AlipayModel):
    comment_num: Optional[str] = None
    comment_tag: Optional[str] = None
    distance: Optional[str] = None
    easy_card_usable_day_count: Optional[str] = None
    fee_info: Optional[RentCarOrderFeeInfo] = None
    isv_discount_amount: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    minor_injury_exemption_amount: Optional[str] = None
    one_price_discount: Optional[str] = None
    quote_id: Optional[str] = None
    service_score: Optional[str] = None
    special_services: Optional[str] = None
    store_code: Optional[str] = None
    store_name: Optional[str] = None
    supplier_name: Optional[str] = None
    support_easy_card_order_ids: Optional[str] = None
    total_amount: Optional[str] = None
    unit_amount: Optional[str] = None
    use_easy_card_total_amount: Optional[str] = None

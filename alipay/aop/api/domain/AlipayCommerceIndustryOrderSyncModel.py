#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIndustryOrderSyncModel(AlipayModel):
    buyer_id: Optional[str] = None
    discount_amount: Optional[str] = None
    industry_info: Optional[str] = None
    merchant_order_no: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_detail_url: Optional[str] = None
    order_extra_info: Optional[ExtraInfo] = None
    order_modify_time: Optional[str] = None
    order_source: Optional[str] = None
    payment_amount: Optional[str] = None
    record_id: Optional[str] = None
    service_code: Optional[str] = None
    service_type: Optional[str] = None
    status: Optional[str] = None
    sub_service_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MarketingProductInfo import MarketingProductInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketingPromotionOrderInfo(AlipayModel):
    assess_amount: Optional[str] = None
    assess_max_amount: Optional[str] = None
    assess_max_quantity: Optional[str] = None
    assess_min_amount: Optional[str] = None
    assess_min_quantity: Optional[str] = None
    assess_quantity: Optional[str] = None
    assess_type: Optional[str] = None
    first_level_emp_id: Optional[str] = None
    inspect_amount: Optional[str] = None
    inspect_quantity: Optional[str] = None
    logistics_bill_no: Optional[str] = None
    logistics_platform: Optional[str] = None
    open_id: Optional[str] = None
    order_create_time: Optional[str] = None
    order_modify_time: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    order_title: Optional[str] = None
    product_list: Optional[List[MarketingProductInfo]] = None
    promo_id: Optional[str] = None
    promo_type: Optional[str] = None
    second_level_emp_id: Optional[str] = None
    service_category_code: Optional[str] = None
    signup_id: Optional[str] = None
    unit_type: Optional[str] = None
    user_id: Optional[str] = None

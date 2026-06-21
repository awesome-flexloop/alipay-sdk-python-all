#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduOrderCourseDetail(AlipayModel):
    course_end_date: Optional[str] = None
    course_id: Optional[str] = None
    course_start_date: Optional[str] = None
    deduction_amount: Optional[str] = None
    deduction_amount_type: Optional[str] = None
    detail_id: Optional[str] = None
    discount: Optional[str] = None
    gift_quantity: Optional[str] = None
    gift_quantity_unit: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    ori_order_id: Optional[str] = None
    original_price: Optional[str] = None
    original_price_after_discount: Optional[str] = None
    payment_type: Optional[str] = None
    purchase_item_type: Optional[str] = None
    quantity: Optional[str] = None
    quantity_unit: Optional[str] = None
    spec_current_price: Optional[str] = None
    spec_id: Optional[str] = None
    spec_name: Optional[str] = None
    suite_commodity_id: Optional[str] = None
    suite_commodity_name: Optional[str] = None
    unpaid_amount: Optional[str] = None

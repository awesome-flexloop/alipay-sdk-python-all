#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CancelRule import CancelRule
from alipay.aop.api.domain.HotelInvoice import HotelInvoice
from alipay.aop.api.domain.NightlyRate import NightlyRate
from alipay.aop.api.domain.RatePlanLabel import RatePlanLabel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RatePlan(AlipayModel):
    booking_rule_ids: Optional[str] = None
    brand_code: Optional[str] = None
    cancel_rules: Optional[List[CancelRule]] = None
    confirm_minutes: Optional[str] = None
    customer_type: Optional[str] = None
    group_short_name: Optional[str] = None
    has_member_right: Optional[str] = None
    identification: Optional[str] = None
    identification_type: Optional[str] = None
    instant_confirmation: Optional[str] = None
    invoice: Optional[HotelInvoice] = None
    nightly_rates: Optional[List[NightlyRate]] = None
    ota_url: Optional[str] = None
    pay_type: Optional[str] = None
    pkg_product_ids: Optional[str] = None
    price_type: Optional[str] = None
    rate_plan_id: Optional[str] = None
    rate_plan_labels: Optional[List[RatePlanLabel]] = None
    rate_plan_name: Optional[str] = None
    refund_rule_id: Optional[str] = None
    refund_rule_ids: Optional[str] = None
    room_id: Optional[str] = None
    status: Optional[str] = None
    supplier_seller_id: Optional[str] = None
    supplier_seller_name: Optional[str] = None
    supplier_source: Optional[str] = None

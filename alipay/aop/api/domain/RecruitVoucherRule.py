#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitVoucherRule(AlipayModel):
    amount_max: Optional[str] = None
    amount_min: Optional[str] = None
    denomination_percent_max: Optional[str] = None
    denomination_percent_min: Optional[str] = None
    floor_amount_max: Optional[str] = None
    floor_amount_min: Optional[str] = None
    origin_amount_max: Optional[str] = None
    origin_amount_min: Optional[str] = None
    publish_end_time_max: Optional[str] = None
    publish_end_time_min: Optional[str] = None
    publish_start_time_max: Optional[str] = None
    publish_start_time_min: Optional[str] = None
    refund_type: Optional[str] = None
    sale_amount_max: Optional[str] = None
    sale_amount_min: Optional[str] = None
    use_channel: Optional[str] = None
    valid_days_after_receive_min: Optional[str] = None
    voucher_activity_type: Optional[str] = None
    voucher_quantity_limit_per_user_max: Optional[str] = None
    voucher_quantity_limit_per_user_min: Optional[str] = None
    voucher_quantity_max: Optional[str] = None
    voucher_quantity_min: Optional[str] = None
    voucher_valid_begin_time_min: Optional[str] = None
    voucher_valid_end_time_max: Optional[str] = None

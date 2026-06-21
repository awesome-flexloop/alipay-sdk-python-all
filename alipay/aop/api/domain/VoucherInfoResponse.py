#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PromotionDurationResponse import PromotionDurationResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherInfoResponse(AlipayModel):
    activity_id: Optional[str] = None
    brand_name: Optional[str] = None
    ceiling_amount: Optional[str] = None
    logo: Optional[str] = None
    promotion_discount: Optional[str] = None
    promotion_duration: Optional[PromotionDurationResponse] = None
    promotion_limit: Optional[str] = None
    threshold_amount: Optional[str] = None
    voucher_amount: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_effective_end_time: Optional[str] = None
    voucher_effective_start_time: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_jump_url: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_status: Optional[str] = None
    voucher_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PromotionDurationResponse import PromotionDurationResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherActivityResponse(AlipayModel):
    activity_describe: Optional[str] = None
    activity_effective_end_time: Optional[str] = None
    activity_effective_start_time: Optional[str] = None
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    ceiling_amount: Optional[str] = None
    promotion_discount: Optional[str] = None
    promotion_duration: Optional[PromotionDurationResponse] = None
    promotion_limit: Optional[str] = None
    threshold_amount: Optional[str] = None
    voucher_amount: Optional[str] = None
    voucher_describe: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_type: Optional[str] = None

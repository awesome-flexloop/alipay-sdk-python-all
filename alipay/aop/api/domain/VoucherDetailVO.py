#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TimePeriodRule import TimePeriodRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDetailVO(AlipayModel):
    activity_id: Optional[str] = None
    amount: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    ceiling_amount: Optional[str] = None
    disable_detail_period: Optional[List[TimePeriodRule]] = None
    discount: Optional[str] = None
    discount_calc_type: Optional[str] = None
    floor_amount: Optional[str] = None
    goods_id: Optional[str] = None
    send_time: Optional[str] = None
    status: Optional[str] = None
    usable_detail_period: Optional[List[TimePeriodRule]] = None
    usable_end_time: Optional[str] = None
    usable_start_time: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_type: Optional[str] = None

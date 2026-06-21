#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnitedVoucherDetail(AlipayModel):
    active_time: Optional[str] = None
    camp_order_id: Optional[str] = None
    ceiling_amount: Optional[str] = None
    description: Optional[str] = None
    discount_type: Optional[str] = None
    expired_time: Optional[str] = None
    from_amount: Optional[str] = None
    prize_id: Optional[str] = None
    prize_send_time: Optional[str] = None
    reduction_ratio: Optional[str] = None
    show_order: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    to_amount: Optional[str] = None
    voucher_biz_code: Optional[str] = None
    voucher_id: Optional[str] = None

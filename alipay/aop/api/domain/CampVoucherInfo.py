#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CampVoucherInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    amount: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    ceiling_amount: Optional[str] = None
    discount: Optional[str] = None
    discount_calc_type: Optional[str] = None
    floor_amount: Optional[str] = None
    goods_id: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_name: Optional[str] = None

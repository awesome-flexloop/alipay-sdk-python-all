#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VcpDiscountInfo import VcpDiscountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenVoucherDTO(AlipayModel):
    available_amount: Optional[str] = None
    discount_info: Optional[VcpDiscountInfo] = None
    extend_info: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_expired: Optional[str] = None
    name: Optional[str] = None
    product_code: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    total_amount: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_id: Optional[str] = None

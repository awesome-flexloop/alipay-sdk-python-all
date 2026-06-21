#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherDisplayInfo(AlipayModel):
    brand_name: Optional[str] = None
    customer_service_mobile: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_detail_images: Optional[str] = None
    voucher_image: Optional[str] = None

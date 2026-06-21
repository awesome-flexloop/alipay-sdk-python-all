#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherDisplayPatternInfo(AlipayModel):
    brand_logo: Optional[str] = None
    brand_logo_url: Optional[str] = None
    brand_name: Optional[str] = None
    customer_service_mobile: Optional[str] = None
    customer_service_url: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_detail_image_urls: Optional[str] = None
    voucher_detail_images: Optional[str] = None
    voucher_image: Optional[str] = None
    voucher_image_url: Optional[str] = None
    voucher_name: Optional[str] = None

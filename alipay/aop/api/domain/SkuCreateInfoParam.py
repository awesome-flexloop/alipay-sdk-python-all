#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InquiryInfoParam import InquiryInfoParam
from alipay.aop.api.domain.InspectInfoParam import InspectInfoParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuCreateInfoParam(AlipayModel):
    external_key: Optional[str] = None
    inquiry_info: Optional[InquiryInfoParam] = None
    inspect_info: Optional[InspectInfoParam] = None
    name: Optional[str] = None
    origin_price: Optional[str] = None
    price: Optional[str] = None
    shelf_code: Optional[str] = None
    show_to_customer: Optional[str] = None
    sku_code: Optional[str] = None
    stock: Optional[str] = None
    upc: Optional[str] = None
    volume_high: Optional[str] = None
    volume_length: Optional[str] = None
    volume_width: Optional[str] = None
    weight: Optional[str] = None
    weight_unit: Optional[str] = None

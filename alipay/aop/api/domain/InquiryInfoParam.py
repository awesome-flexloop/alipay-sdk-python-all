#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InquiryInfoParam(AlipayModel):
    gift_num: Optional[str] = None
    hospital_city: Optional[str] = None
    hospital_level: Optional[str] = None
    product_desc: Optional[str] = None
    product_scene: Optional[str] = None
    service_desc: Optional[str] = None
    service_time: Optional[str] = None
    service_time_unit: Optional[str] = None
    show_applicability: Optional[str] = None
    sku_tag: Optional[str] = None
    supplier: Optional[str] = None

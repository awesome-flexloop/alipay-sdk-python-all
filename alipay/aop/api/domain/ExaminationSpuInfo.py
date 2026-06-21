#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExaminationPackageItem import ExaminationPackageItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationSpuInfo(AlipayModel):
    combination_product: Optional[str] = None
    description: Optional[str] = None
    fulfillment_desc: Optional[str] = None
    fulfillment_type: Optional[str] = None
    indicators: Optional[str] = None
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    notice_info: Optional[str] = None
    package_items: Optional[List[ExaminationPackageItem]] = None
    price: Optional[str] = None
    specification: Optional[str] = None
    spu_id: Optional[str] = None
    spu_title: Optional[str] = None
    vendor_code: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandBoxDetail import BrandBoxDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBrandItems(AlipayModel):
    box_status: Optional[str] = None
    brand_box_keywords: Optional[str] = None
    brand_template_id: Optional[str] = None
    data: Optional[List[BrandBoxDetail]] = None
    merchant_type: Optional[str] = None
    template_id: Optional[str] = None

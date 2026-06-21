#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleAssessProductVO(AlipayModel):
    assess_amount: Optional[str] = None
    assess_min_amount: Optional[str] = None
    assess_min_quality: Optional[str] = None
    assess_quality: Optional[str] = None
    assess_type: Optional[str] = None
    out_sku_id: Optional[str] = None
    out_sku_name: Optional[str] = None
    product_category: Optional[str] = None
    product_code: Optional[str] = None
    product_logo: Optional[str] = None
    product_name: Optional[str] = None
    unit_type: Optional[str] = None

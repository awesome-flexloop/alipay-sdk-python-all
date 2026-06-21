#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQcReportProductInfo(AlipayModel):
    estimated_price: Optional[str] = None
    imei: Optional[str] = None
    is_recycle: Optional[str] = None
    product_code: Optional[str] = None
    product_image_id: Optional[str] = None
    product_name: Optional[str] = None
    real_price: Optional[str] = None
    sku_id: Optional[str] = None

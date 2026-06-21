#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeIndustryLocationUploadModel(AlipayModel):
    biz_scene: Optional[str] = None
    can_use: Optional[str] = None
    ext_info: Optional[str] = None
    latitude: Optional[str] = None
    location_address: Optional[str] = None
    location_code: Optional[str] = None
    location_name: Optional[str] = None
    longitude: Optional[str] = None
    product_code: Optional[str] = None

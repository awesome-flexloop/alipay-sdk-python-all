#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniBenefitMultibundleConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    category_code: Optional[str] = None
    device_id: Optional[str] = None
    latitude: Optional[str] = None
    login_mobile_id: Optional[str] = None
    longitude: Optional[str] = None
    product_id: Optional[str] = None

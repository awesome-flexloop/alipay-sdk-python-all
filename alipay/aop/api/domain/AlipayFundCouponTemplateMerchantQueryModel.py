#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundCouponTemplateMerchantQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None

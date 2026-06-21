#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleBrand import RecycleBrand
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleProductDTO(AlipayModel):
    product_brand_info: Optional[RecycleBrand] = None
    product_code: Optional[str] = None
    product_logo_url: Optional[str] = None
    product_name: Optional[str] = None
    stain_pic_url: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandFileInfoOpenApi import BrandFileInfoOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnStandardBrandAddInfoOpenApi(AlipayModel):
    biz_type: Optional[str] = None
    brand_category: Optional[str] = None
    brand_category_name: Optional[str] = None
    certification_files: Optional[List[BrandFileInfoOpenApi]] = None
    certification_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SearchBrandBoxInfo import SearchBrandBoxInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandInfos(AlipayModel):
    box_exclusive_info: Optional[SearchBrandBoxInfo] = None
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None

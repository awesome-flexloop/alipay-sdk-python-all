#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BrandDetail import BrandDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOrderBrandDetail(AlipayModel):
    brand_detail: Optional[BrandDetail] = None
    key: Optional[str] = None

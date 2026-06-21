#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandResult import BrandResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantBrandListResult(AlipayModel):
    brand_list_result: Optional[List[BrandResult]] = None

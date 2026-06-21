#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuStockDetail import SkuStockDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemStockModifyModel(AlipayModel):
    skus_data: Optional[List[SkuStockDetail]] = None
    store_code: Optional[str] = None

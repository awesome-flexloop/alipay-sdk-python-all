#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuPriceDeatail import SkuPriceDeatail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemPriceModifyModel(AlipayModel):
    skus_data: Optional[List[SkuPriceDeatail]] = None
    store_code: Optional[str] = None

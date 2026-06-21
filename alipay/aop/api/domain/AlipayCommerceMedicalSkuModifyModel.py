#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuSimpleInfoParam import SkuSimpleInfoParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSkuModifyModel(AlipayModel):
    sku_list: Optional[List[SkuSimpleInfoParam]] = None
    store_code: Optional[str] = None

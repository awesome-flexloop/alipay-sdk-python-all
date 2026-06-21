#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentSkuAttrInfo import RentSkuAttrInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentSkuInfo(AlipayModel):
    attrs: Optional[List[RentSkuAttrInfo]] = None
    out_sku_id: Optional[str] = None
    sku_name: Optional[str] = None
    spu_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuUpdateInfoParam import SkuUpdateInfoParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemUpdateInfoParam(AlipayModel):
    disease_code: Optional[str] = None
    disease_name: Optional[str] = None
    insurance: Optional[str] = None
    insurance_code: Optional[str] = None
    item_code: Optional[str] = None
    sku_list: Optional[List[SkuUpdateInfoParam]] = None
    status: Optional[str] = None
    tag_code: Optional[str] = None

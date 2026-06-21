#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuUpdateByCodeParam import SkuUpdateByCodeParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemUpdateByIdParam(AlipayModel):
    disease_code: Optional[str] = None
    disease_name: Optional[str] = None
    insurance: Optional[str] = None
    insurance_code: Optional[str] = None
    item_id: Optional[str] = None
    sku_list: Optional[List[SkuUpdateByCodeParam]] = None
    tag_code: Optional[str] = None

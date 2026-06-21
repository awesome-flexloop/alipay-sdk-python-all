#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishMaterialSimplifyInfo import KbdishMaterialSimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishSkuSimplifyInfo(AlipayModel):
    material_group_list: Optional[List[KbdishMaterialSimplifyInfo]] = None
    out_sku_id: Optional[str] = None
    price: Optional[str] = None
    spec_01_group_name: Optional[str] = None
    spec_01_id: Optional[str] = None
    spec_01_name: Optional[str] = None
    spec_01_sort: Optional[str] = None
    spec_02_group_name: Optional[str] = None
    spec_02_id: Optional[str] = None
    spec_02_name: Optional[str] = None
    spec_02_sort: Optional[str] = None

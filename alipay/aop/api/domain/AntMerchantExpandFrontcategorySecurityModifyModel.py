#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MaterialModifyInfo import MaterialModifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandFrontcategorySecurityModifyModel(AlipayModel):
    description: Optional[str] = None
    front_category_id: Optional[str] = None
    material_list: Optional[List[MaterialModifyInfo]] = None
    name: Optional[str] = None

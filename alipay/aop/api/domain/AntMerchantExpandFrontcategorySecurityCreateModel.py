#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MaterialCreateInfo import MaterialCreateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandFrontcategorySecurityCreateModel(AlipayModel):
    description: Optional[str] = None
    material_list: Optional[List[MaterialCreateInfo]] = None
    name: Optional[str] = None
    scene: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None

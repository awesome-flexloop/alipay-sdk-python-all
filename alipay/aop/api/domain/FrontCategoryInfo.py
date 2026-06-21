#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MaterialInfo import MaterialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FrontCategoryInfo(AlipayModel):
    description: Optional[str] = None
    front_category_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    material_list: Optional[List[MaterialInfo]] = None
    name: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CoreMaterialItemRelation import CoreMaterialItemRelation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierCoreMaterialInfo(AlipayModel):
    material_id: Optional[str] = None
    material_name: Optional[str] = None
    memo: Optional[str] = None
    produce_period: Optional[str] = None
    relation_item_list: Optional[List[CoreMaterialItemRelation]] = None
    specs: Optional[str] = None
    sub_type: Optional[str] = None
    type: Optional[str] = None

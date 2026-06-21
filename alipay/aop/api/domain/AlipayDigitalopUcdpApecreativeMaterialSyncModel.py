#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApeItemMaterial import ApeItemMaterial
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApecreativeMaterialSyncModel(AlipayModel):
    create_type: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    item_material_list: Optional[List[ApeItemMaterial]] = None
    project_id: Optional[str] = None

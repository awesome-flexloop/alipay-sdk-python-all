#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdMateriallibraryDeleteModel(AlipayModel):
    material_type: Optional[str] = None
    principal_tag: Optional[str] = None
    user_material_id_list: Optional[str] = None

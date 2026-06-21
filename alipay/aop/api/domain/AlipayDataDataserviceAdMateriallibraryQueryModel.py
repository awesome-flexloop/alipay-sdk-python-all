#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdMateriallibraryQueryModel(AlipayModel):
    current: Optional[str] = None
    height: Optional[str] = None
    material_type: Optional[str] = None
    name: Optional[str] = None
    page_size: Optional[str] = None
    principal_tag: Optional[str] = None
    user_material_lib_id: Optional[str] = None
    width: Optional[str] = None

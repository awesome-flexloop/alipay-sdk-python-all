#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdMateriallibraryAddModel(AlipayModel):
    file_id: Optional[str] = None
    file_name: Optional[str] = None
    material_type: Optional[str] = None
    principal_tag: Optional[str] = None

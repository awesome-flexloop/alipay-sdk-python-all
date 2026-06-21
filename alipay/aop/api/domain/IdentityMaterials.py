#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IdentityMaterials(AlipayModel):
    content_type: Optional[str] = None
    description: Optional[str] = None
    material_content: Optional[str] = None
    material_name: Optional[str] = None
    material_type: Optional[str] = None
    pic_urls: Optional[str] = None

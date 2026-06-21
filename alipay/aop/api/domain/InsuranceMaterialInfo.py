#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuranceMaterialInfo(AlipayModel):
    material_content: Optional[str] = None
    material_desc: Optional[str] = None
    material_type: Optional[str] = None

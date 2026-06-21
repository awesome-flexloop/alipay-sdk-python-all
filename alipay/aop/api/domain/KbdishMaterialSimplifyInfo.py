#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishMaterialSimplifyInfo(AlipayModel):
    material_detail_list: Optional[str] = None
    material_rule: Optional[str] = None
    name: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ModuleVO import ModuleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OuterProductVO(AlipayModel):
    module_items: Optional[List[ModuleVO]] = None
    outer_product_code: Optional[str] = None
    outer_product_id: Optional[str] = None

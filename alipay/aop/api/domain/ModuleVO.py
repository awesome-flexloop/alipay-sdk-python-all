#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ModuleValueVO import ModuleValueVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ModuleVO(AlipayModel):
    module_code: Optional[str] = None
    module_name: Optional[str] = None
    module_value_items: Optional[List[ModuleValueVO]] = None
    rule_conditions: Optional[str] = None

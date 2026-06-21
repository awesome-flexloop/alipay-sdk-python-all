#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieActivitySchemaModel import FengdieActivitySchemaModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieActivityComponentModel(AlipayModel):
    component_data: Optional[List[FengdieActivitySchemaModel]] = None
    name: Optional[str] = None

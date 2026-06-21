#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComponentContextResponse(AlipayModel):
    component_code: Optional[str] = None
    property_model_map: Optional[str] = None

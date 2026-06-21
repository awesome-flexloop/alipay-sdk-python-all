#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GuardrailsContent(AlipayModel):
    property_code: Optional[str] = None
    property_format: Optional[str] = None
    property_value: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DynamicAttributeVO(AlipayModel):
    attr_alias: Optional[str] = None
    attr_value: Optional[str] = None
    value_type: Optional[str] = None

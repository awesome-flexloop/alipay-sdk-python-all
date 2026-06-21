#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttributeValueInfo(AlipayModel):
    alias: Optional[str] = None
    value: Optional[str] = None
    value_id: Optional[str] = None

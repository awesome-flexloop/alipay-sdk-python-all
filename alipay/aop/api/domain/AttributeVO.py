#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttributeVO(AlipayModel):
    is_required: Optional[str] = None
    key: Optional[str] = None
    length: Optional[str] = None
    name: Optional[str] = None
    range: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataOutputParam(AlipayModel):
    content: Optional[str] = None
    property: Optional[str] = None

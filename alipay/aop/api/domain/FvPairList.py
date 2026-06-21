#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FvPairList(AlipayModel):
    field_code: Optional[str] = None
    field_value: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsEndorseItem(AlipayModel):
    new_value: Optional[str] = None
    old_value: Optional[str] = None
    type: Optional[str] = None

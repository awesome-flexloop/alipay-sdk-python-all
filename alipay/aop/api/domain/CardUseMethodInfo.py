#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardUseMethodInfo(AlipayModel):
    use_method_type: Optional[str] = None
    use_path: Optional[str] = None

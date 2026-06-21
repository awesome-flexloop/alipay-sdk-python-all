#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPageOldcontextTransferModel(AlipayModel):
    param_one: Optional[str] = None
    param_three: Optional[str] = None
    param_two: Optional[str] = None

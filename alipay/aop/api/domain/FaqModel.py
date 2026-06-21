#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaqModel(AlipayModel):
    column_a: Optional[str] = None
    column_q: Optional[str] = None

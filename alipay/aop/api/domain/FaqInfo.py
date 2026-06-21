#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaqInfo(AlipayModel):
    answer: Optional[str] = None
    expand: Optional[str] = None
    question: Optional[str] = None

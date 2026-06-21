#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatUsage(AlipayModel):
    input_count: Optional[str] = None
    output_count: Optional[str] = None
    token_count: Optional[str] = None

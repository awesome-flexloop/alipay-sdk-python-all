#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DstDetail(AlipayModel):
    content: Optional[str] = None
    intent: Optional[str] = None
    stream_output: Optional[str] = None

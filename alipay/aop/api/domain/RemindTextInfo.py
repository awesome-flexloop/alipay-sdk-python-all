#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RemindTextInfo(AlipayModel):
    has_special_text: Optional[str] = None
    length: Optional[str] = None
    start_index: Optional[str] = None
    text: Optional[str] = None

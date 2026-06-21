#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BackgroundWordInfo(AlipayModel):
    background_word: Optional[str] = None
    fail_reason: Optional[str] = None
    status: Optional[str] = None

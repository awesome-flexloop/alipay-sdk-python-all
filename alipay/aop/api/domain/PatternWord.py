#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PatternWord(AlipayModel):
    app_url: Optional[str] = None
    icon_url: Optional[str] = None
    mp_url: Optional[str] = None
    pc_url: Optional[str] = None
    touch_url: Optional[str] = None
    word: Optional[str] = None

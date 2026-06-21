#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Solution(AlipayModel):
    available_pause_days: Optional[str] = None
    code: Optional[str] = None
    name: Optional[str] = None
    need_notes: Optional[str] = None

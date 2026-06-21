#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenePayCode(AlipayModel):
    code: Optional[str] = None
    code_type: Optional[str] = None
    expire_date: Optional[str] = None
    start_date: Optional[str] = None

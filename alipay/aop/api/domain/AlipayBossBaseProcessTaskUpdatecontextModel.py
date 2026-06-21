#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessTaskUpdatecontextModel(AlipayModel):
    context: Optional[str] = None
    priority: Optional[str] = None
    puid: Optional[str] = None
    sub_contexts: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Scene import Scene
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CodeInfo(AlipayModel):
    goto_url: Optional[str] = None
    scene: Optional[Scene] = None

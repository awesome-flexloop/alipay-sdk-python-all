#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcrowdUseContext(AlipayModel):
    debug: Optional[str] = None
    owner: Optional[str] = None
    scene_code: Optional[str] = None
    show_delay: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FenceDto import FenceDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Area(AlipayModel):
    fences: Optional[List[FenceDto]] = None

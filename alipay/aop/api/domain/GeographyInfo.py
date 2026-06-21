#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GeographyInfo(AlipayModel):
    code: Optional[str] = None
    score: Optional[str] = None

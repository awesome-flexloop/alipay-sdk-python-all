#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommonPageConfig(AlipayModel):
    background_image: Optional[str] = None
    float_diaphaneity: Optional[str] = None

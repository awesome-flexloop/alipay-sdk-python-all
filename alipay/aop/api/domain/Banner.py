#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Banner(AlipayModel):
    link: Optional[str] = None
    picture: Optional[str] = None

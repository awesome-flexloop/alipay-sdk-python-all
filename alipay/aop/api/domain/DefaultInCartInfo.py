#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DefaultInCartInfo(AlipayModel):
    default_num: Optional[str] = None
    link_guest: Optional[str] = None
    per_num: Optional[str] = None

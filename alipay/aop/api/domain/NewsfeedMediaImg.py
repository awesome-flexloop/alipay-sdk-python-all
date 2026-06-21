#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsfeedMediaImg(AlipayModel):
    height: Optional[str] = None
    src: Optional[str] = None
    width: Optional[str] = None

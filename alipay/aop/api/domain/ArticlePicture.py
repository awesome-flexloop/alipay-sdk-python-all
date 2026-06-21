#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArticlePicture(AlipayModel):
    desc: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    type: Optional[str] = None

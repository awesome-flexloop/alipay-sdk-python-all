#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImageInfos(AlipayModel):
    image: Optional[str] = None
    image_type: Optional[str] = None
    md_5: Optional[str] = None
    name: Optional[str] = None

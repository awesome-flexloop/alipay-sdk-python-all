#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PhotoInfo(AlipayModel):
    img_height: Optional[str] = None
    img_width: Optional[str] = None
    name: Optional[str] = None
    photo_size: Optional[str] = None
    photo_url: Optional[str] = None

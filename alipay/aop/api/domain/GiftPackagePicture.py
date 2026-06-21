#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftPackagePicture(AlipayModel):
    img_index: Optional[str] = None
    img_url: Optional[str] = None

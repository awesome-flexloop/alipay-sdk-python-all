#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataAutodamageRequestImageInfo(AlipayModel):
    image_name: Optional[str] = None
    image_path: Optional[str] = None

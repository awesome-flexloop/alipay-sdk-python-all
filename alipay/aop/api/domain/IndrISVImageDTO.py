#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVImageDTO(AlipayModel):
    image_format: Optional[str] = None
    image_id: Optional[str] = None
    image_type: Optional[str] = None
    image_url: Optional[str] = None

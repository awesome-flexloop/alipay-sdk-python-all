#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdvertItem(AlipayModel):
    img_url: Optional[str] = None
    link_type: Optional[str] = None
    link_url: Optional[str] = None
    name: Optional[str] = None

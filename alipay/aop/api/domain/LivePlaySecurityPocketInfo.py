#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LivePlaySecurityPocketInfo(AlipayModel):
    content: Optional[str] = None
    image_url: Optional[str] = None
    item_id: Optional[str] = None
    item_type: Optional[str] = None
    title: Optional[str] = None

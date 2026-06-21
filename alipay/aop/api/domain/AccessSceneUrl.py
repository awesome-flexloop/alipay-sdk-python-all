#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessSceneUrl(AlipayModel):
    access_url: Optional[str] = None
    scheme_url: Optional[str] = None
    text: Optional[str] = None

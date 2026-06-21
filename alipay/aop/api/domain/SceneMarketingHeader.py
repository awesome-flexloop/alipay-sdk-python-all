#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneMarketingHeader(AlipayModel):
    icon: Optional[str] = None
    sub_title: Optional[str] = None
    summary: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None

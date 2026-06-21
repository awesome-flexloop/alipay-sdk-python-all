#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UrlInfoList(AlipayModel):
    ai: Optional[str] = None
    collect_type: Optional[str] = None
    icon: Optional[str] = None
    subtitle: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AosSearchItem(AlipayModel):
    biz_id: Optional[str] = None
    meta: Optional[str] = None
    sequence: Optional[str] = None
    snippet: Optional[str] = None
    text: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None

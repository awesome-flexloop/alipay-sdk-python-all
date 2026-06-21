#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayWidgetCardTplItemSimplifyInfo(AlipayModel):
    content: Optional[str] = None
    content_fill_mode: Optional[str] = None
    key: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
    url_fill_mode: Optional[str] = None

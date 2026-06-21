#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KeyInfo(AlipayModel):
    filter_change: Optional[str] = None
    page_key: Optional[str] = None
    search_type: Optional[str] = None
    second_page_key: Optional[str] = None

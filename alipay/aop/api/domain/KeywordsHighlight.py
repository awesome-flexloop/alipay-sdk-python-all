#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KeywordsHighlight(AlipayModel):
    searchable_text: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None

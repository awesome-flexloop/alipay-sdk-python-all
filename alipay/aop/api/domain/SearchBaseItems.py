#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBaseItems(AlipayModel):
    can_search: Optional[str] = None
    key_words: Optional[str] = None

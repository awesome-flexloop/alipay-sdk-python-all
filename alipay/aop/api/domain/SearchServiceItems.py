#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchServiceItems(AlipayModel):
    box_status: Optional[str] = None
    category_codes: Optional[str] = None
    key_words: Optional[str] = None
    template_id: Optional[str] = None

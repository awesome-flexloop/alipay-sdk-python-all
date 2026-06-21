#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TextLanguageReq import TextLanguageReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommonTextReq(AlipayModel):
    language_list: Optional[List[TextLanguageReq]] = None
    note: Optional[str] = None
    tag_list: Optional[str] = None
    text_key: Optional[str] = None

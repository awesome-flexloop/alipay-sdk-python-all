#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TextLanguageDTO import TextLanguageDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FindTextDTO(AlipayModel):
    language_list: Optional[List[TextLanguageDTO]] = None
    text_key: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeywordVO import KeywordVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MsgTemplateContentVO(AlipayModel):
    jump_url: Optional[str] = None
    keyword_list: Optional[List[KeywordVO]] = None
    title: Optional[str] = None

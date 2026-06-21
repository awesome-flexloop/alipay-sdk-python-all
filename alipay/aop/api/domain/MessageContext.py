#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MessageTemplateKeyword import MessageTemplateKeyword
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MessageContext(AlipayModel):
    action_name: Optional[str] = None
    first: Optional[MessageTemplateKeyword] = None
    head_color: Optional[str] = None
    keyword_1: Optional[MessageTemplateKeyword] = None
    keyword_2: Optional[MessageTemplateKeyword] = None
    remark: Optional[MessageTemplateKeyword] = None
    url: Optional[str] = None

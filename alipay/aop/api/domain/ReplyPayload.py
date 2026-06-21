#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReplyChatContent import ReplyChatContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReplyPayload(AlipayModel):
    reply_content: Optional[ReplyChatContent] = None
    reply_type: Optional[str] = None

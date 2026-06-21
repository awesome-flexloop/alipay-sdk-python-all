#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileAttachment import FileAttachment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatPayload(AlipayModel):
    attachments: Optional[List[FileAttachment]] = None
    ctx_params: Optional[str] = None
    query: Optional[str] = None

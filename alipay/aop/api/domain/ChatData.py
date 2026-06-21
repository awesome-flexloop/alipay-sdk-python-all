#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChatChunk import ChatChunk
from alipay.aop.api.domain.ChatError import ChatError
from alipay.aop.api.domain.ChatHeader import ChatHeader
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatData(AlipayModel):
    chunk: Optional[ChatChunk] = None
    error: Optional[ChatError] = None
    header: Optional[ChatHeader] = None
    type: Optional[str] = None

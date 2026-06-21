#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskInnovateSalesgptChatSendModel(AlipayModel):
    chat_bot_id: Optional[str] = None
    mer_pid: Optional[str] = None
    message_content: Optional[str] = None
    message_type: Optional[str] = None
    open_id: Optional[str] = None
    source_app_id: Optional[str] = None
    user_id: Optional[str] = None

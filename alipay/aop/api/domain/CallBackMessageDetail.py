#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CallBackMessageDetail(AlipayModel):
    answer_time: Optional[str] = None
    batch_id: Optional[str] = None
    call_begin_time: Optional[str] = None
    call_id: Optional[str] = None
    chat_record: Optional[str] = None
    chats: Optional[str] = None
    hangup_time: Optional[str] = None
    import_time: Optional[str] = None
    individual_tag: Optional[str] = None
    intent_description: Optional[str] = None
    intent_tag: Optional[str] = None
    keywords: Optional[str] = None
    ring_time: Optional[str] = None
    sms_size: Optional[str] = None
    speaking_duration: Optional[str] = None
    speaking_turns: Optional[str] = None
    status_code: Optional[str] = None
    status_description: Optional[str] = None
    success: Optional[str] = None
    task_id: Optional[str] = None
    template_id: Optional[str] = None

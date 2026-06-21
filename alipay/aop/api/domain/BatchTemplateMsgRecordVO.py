#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MsgTemplateContentVO import MsgTemplateContentVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchTemplateMsgRecordVO(AlipayModel):
    batch_msg_id: Optional[str] = None
    crowd_code: Optional[str] = None
    msg_content: Optional[MsgTemplateContentVO] = None
    msg_send_count: Optional[str] = None
    msg_send_status: Optional[str] = None
    msg_send_time: Optional[str] = None
    template_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCliveReadmessageBatchsendModel(AlipayModel):
    conversation_id: Optional[str] = None
    message_ids: Optional[str] = None
    read_time: Optional[str] = None

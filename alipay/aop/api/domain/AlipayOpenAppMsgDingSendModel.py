#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppMsgDingSendModel(AlipayModel):
    agent_id: Optional[str] = None
    content: Optional[str] = None
    goto_url: Optional[str] = None
    image_url: Optional[str] = None
    msg_type: Optional[str] = None
    receiver: Optional[str] = None
    title: Optional[str] = None
    user_ids: Optional[str] = None

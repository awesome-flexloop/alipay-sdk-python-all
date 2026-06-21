#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIservicePromotioncoreChatCreateModel(AlipayModel):
    channel: Optional[str] = None
    history: Optional[str] = None
    message_id: Optional[str] = None
    message_info: Optional[str] = None
    return_type: Optional[str] = None
    scene: Optional[str] = None
    session_id: Optional[str] = None
    tenant_id: Optional[str] = None

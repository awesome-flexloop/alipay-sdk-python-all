#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotroomdeviceEventSendModel(AlipayModel):
    biztid: Optional[str] = None
    door_state: Optional[str] = None
    face_id: Optional[str] = None
    reason: Optional[str] = None
    request_id: Optional[str] = None

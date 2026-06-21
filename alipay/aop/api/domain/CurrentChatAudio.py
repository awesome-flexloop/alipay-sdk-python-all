#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AudioValueRequest import AudioValueRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CurrentChatAudio(AlipayModel):
    type: Optional[str] = None
    value: Optional[AudioValueRequest] = None

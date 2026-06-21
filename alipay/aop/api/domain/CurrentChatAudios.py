#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AudioValueRequest import AudioValueRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CurrentChatAudios(AlipayModel):
    type: Optional[str] = None
    value: Optional[List[AudioValueRequest]] = None

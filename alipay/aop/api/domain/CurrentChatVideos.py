#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VideoValueRequest import VideoValueRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CurrentChatVideos(AlipayModel):
    type: Optional[str] = None
    value: Optional[List[VideoValueRequest]] = None

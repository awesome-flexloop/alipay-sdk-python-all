#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StreamContent(AlipayModel):
    reply_cmd: Optional[str] = None
    stream_type: Optional[str] = None
    template_code: Optional[str] = None
    template_data: Optional[str] = None
    text: Optional[str] = None

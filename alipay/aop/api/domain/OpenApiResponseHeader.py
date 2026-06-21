#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiResponseHeader(AlipayModel):
    conversation_id: Optional[str] = None
    response_id: Optional[str] = None
    status_code: Optional[str] = None
    status_message: Optional[str] = None
    sub_status_code: Optional[str] = None

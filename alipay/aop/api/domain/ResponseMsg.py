#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ResponseContent import ResponseContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResponseMsg(AlipayModel):
    content: Optional[ResponseContent] = None
    type: Optional[str] = None

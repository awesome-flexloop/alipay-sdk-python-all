#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileValueRequest import FileValueRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CurrentChatFiles(AlipayModel):
    type: Optional[str] = None
    value: Optional[List[FileValueRequest]] = None

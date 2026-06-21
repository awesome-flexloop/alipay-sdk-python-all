#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotContentModuleInfo(AlipayModel):
    content_sign: Optional[str] = None
    data: Optional[str] = None
    id: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None

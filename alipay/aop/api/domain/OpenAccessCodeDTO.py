#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenAccessCodeDTO(AlipayModel):
    access_code: Optional[str] = None
    auth_code: Optional[str] = None
    expire_time: Optional[str] = None

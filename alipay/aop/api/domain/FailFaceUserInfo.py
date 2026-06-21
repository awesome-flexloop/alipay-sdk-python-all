#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FailFaceUserInfo(AlipayModel):
    fail_code: Optional[str] = None
    fail_message: Optional[str] = None
    retry: Optional[str] = None
    unique_id: Optional[str] = None

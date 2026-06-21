#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdUserCreateModel(AlipayModel):
    alipay_pid: Optional[str] = None
    biz_token: Optional[str] = None
    status: Optional[str] = None

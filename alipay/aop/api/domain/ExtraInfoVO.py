#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtraInfoVO(AlipayModel):
    maomao_friend: Optional[str] = None
    maomao_register: Optional[str] = None
    taobao_id: Optional[str] = None

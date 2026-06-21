#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenAccessTokenDTO(AlipayModel):
    access_token: Optional[str] = None
    access_token_expire_time: Optional[str] = None
    refresh_token: Optional[str] = None
    refresh_token_expire_time: Optional[str] = None

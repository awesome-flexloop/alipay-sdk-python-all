#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserInfoVO(AlipayModel):
    birthday: Optional[str] = None
    head_url: Optional[str] = None
    nick_name: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None

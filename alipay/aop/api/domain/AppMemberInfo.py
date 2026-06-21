#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppMemberInfo(AlipayModel):
    gmt_invite: Optional[str] = None
    gmt_join: Optional[str] = None
    logon_id: Optional[str] = None
    nick_name: Optional[str] = None
    open_id: Optional[str] = None
    portrait: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberInfo(AlipayModel):
    gender: Optional[str] = None
    group_nick_name: Optional[str] = None
    inviter_uid: Optional[str] = None
    member_img: Optional[str] = None
    nick_name: Optional[str] = None
    uid: Optional[str] = None

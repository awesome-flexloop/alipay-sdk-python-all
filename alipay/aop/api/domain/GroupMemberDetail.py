#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMemberDetail(AlipayModel):
    group_nick_name: Optional[str] = None
    invite_id: Optional[str] = None
    invite_open_id: Optional[str] = None
    join_scene: Optional[str] = None
    join_time: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None

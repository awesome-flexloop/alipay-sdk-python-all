#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupUserVO(AlipayModel):
    invite_id: Optional[str] = None
    invite_open_id: Optional[str] = None
    join_scene: Optional[str] = None
    join_time: Optional[str] = None
    login_id: Optional[str] = None
    open_id: Optional[str] = None
    promote_channel_keys: Optional[str] = None
    union_id_from_invite_id: Optional[str] = None
    union_id_from_user_id: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None

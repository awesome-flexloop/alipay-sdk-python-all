#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FriendListVO(AlipayModel):
    head_img: Optional[str] = None
    open_id: Optional[str] = None
    real_friend: Optional[str] = None
    user_id: Optional[str] = None
    view_name: Optional[str] = None

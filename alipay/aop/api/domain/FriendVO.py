#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FriendVO(AlipayModel):
    friend_openid: Optional[str] = None
    head_img: Optional[str] = None
    relation: Optional[str] = None
    view_name: Optional[str] = None

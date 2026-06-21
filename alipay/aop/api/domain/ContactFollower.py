#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContactFollower(AlipayModel):
    avatar: Optional[str] = None
    default_avatar: Optional[str] = None
    each_record_flag: Optional[str] = None
    user_id: Optional[str] = None

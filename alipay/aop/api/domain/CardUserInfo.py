#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardUserInfo(AlipayModel):
    open_id: Optional[str] = None
    user_uni_id: Optional[str] = None
    user_uni_id_type: Optional[str] = None

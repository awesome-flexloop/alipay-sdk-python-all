#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseGroupmemberAddModel(AlipayModel):
    friend_validate: Optional[str] = None
    group_id: Optional[str] = None
    open_ids: Optional[str] = None
    user_ids: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolFengdieMemberCreateModel(AlipayModel):
    nick: Optional[str] = None
    operator: Optional[str] = None
    origin_user_id: Optional[str] = None
    space_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiUserDetailInfo(AlipayModel):
    award_invitee: Optional[str] = None
    award_inviter: Optional[str] = None
    icon: Optional[str] = None
    index: Optional[str] = None
    name: Optional[str] = None
    uid: Optional[str] = None

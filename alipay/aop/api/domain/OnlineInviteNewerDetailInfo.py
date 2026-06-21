#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OnlineInviteNewerDetailInfo(AlipayModel):
    fst_login_time: Optional[str] = None
    invite_time: Optional[str] = None
    invited_phone: Optional[str] = None
    partner_id: Optional[str] = None
    pid: Optional[str] = None
    user_cert_time: Optional[str] = None

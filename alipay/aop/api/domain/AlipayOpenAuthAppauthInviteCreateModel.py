#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthAppauthInviteCreateModel(AlipayModel):
    auth_app_id: Optional[str] = None
    redirect_url: Optional[str] = None
    state: Optional[str] = None

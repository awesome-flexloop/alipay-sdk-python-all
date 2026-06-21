#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthResauthCheckModel(AlipayModel):
    auth_scene: Optional[str] = None
    authorize_pid: Optional[str] = None
    pid: Optional[str] = None

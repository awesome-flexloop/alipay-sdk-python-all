#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthLoginApplyModel(AlipayModel):
    login_channel: Optional[str] = None
    sign_from: Optional[str] = None
    target_url: Optional[str] = None

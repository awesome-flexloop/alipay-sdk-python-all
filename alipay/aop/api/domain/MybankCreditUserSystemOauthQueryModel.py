#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditUserSystemOauthQueryModel(AlipayModel):
    code: Optional[str] = None
    grant_type: Optional[str] = None
    refresh_token: Optional[str] = None

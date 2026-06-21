#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthenticationInfo import AuthenticationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskAuthenticationInitializeModel(AlipayModel):
    authentication_info: Optional[AuthenticationInfo] = None
    biz_info: Optional[str] = None
    env_info: Optional[str] = None

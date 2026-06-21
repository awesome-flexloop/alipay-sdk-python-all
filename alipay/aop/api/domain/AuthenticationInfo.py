#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthenticationScene import AuthenticationScene
from alipay.aop.api.domain.PrincipalInfo import PrincipalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthenticationInfo(AlipayModel):
    authentication_scene: Optional[AuthenticationScene] = None
    biz_id: Optional[str] = None
    extend_info: Optional[str] = None
    principal_info: Optional[PrincipalInfo] = None

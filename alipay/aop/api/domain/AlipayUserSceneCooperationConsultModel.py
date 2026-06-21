#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlipayUserPrincipalInfo import AlipayUserPrincipalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserSceneCooperationConsultModel(AlipayModel):
    invite_scene: Optional[str] = None
    partner_id: Optional[str] = None
    pid: Optional[str] = None
    principal: Optional[AlipayUserPrincipalInfo] = None
    scene: Optional[str] = None

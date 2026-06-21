#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlipayUserPrincipalInfo import AlipayUserPrincipalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserNewsceneTagQueryModel(AlipayModel):
    principal: Optional[AlipayUserPrincipalInfo] = None
    query_tags: Optional[str] = None
    scene: Optional[str] = None

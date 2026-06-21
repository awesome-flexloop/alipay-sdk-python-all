#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SecurityScene import SecurityScene
from alipay.aop.api.domain.ServiceContext import ServiceContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskPolicyQueryModel(AlipayModel):
    risk_type: Optional[str] = None
    security_scene: Optional[SecurityScene] = None
    service_context: Optional[ServiceContext] = None

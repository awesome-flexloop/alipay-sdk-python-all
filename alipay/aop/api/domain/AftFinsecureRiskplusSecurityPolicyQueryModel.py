#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EventInfo import EventInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftFinsecureRiskplusSecurityPolicyQueryModel(AlipayModel):
    event_info: Optional[EventInfo] = None
    product_instance_id: Optional[str] = None

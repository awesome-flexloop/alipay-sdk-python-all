#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceProductAbilityInfo(AlipayModel):
    id: Optional[str] = None
    service_ability: Optional[str] = None
    service_ability_name: Optional[str] = None
    service_id: Optional[str] = None

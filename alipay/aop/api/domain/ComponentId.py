#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessId import BusinessId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComponentId(AlipayModel):
    business_id: Optional[BusinessId] = None
    source_id: Optional[str] = None
    system_type: Optional[str] = None
    task_id: Optional[str] = None

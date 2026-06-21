#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IcrowdUseContext import IcrowdUseContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcrowdUseParam(AlipayModel):
    context: Optional[IcrowdUseContext] = None
    external_info: Optional[str] = None
    method_id: Optional[str] = None

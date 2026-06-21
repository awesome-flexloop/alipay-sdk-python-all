#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgmComponentInstanceDTO(AlipayModel):
    id: Optional[str] = None
    name: Optional[str] = None
    template_code: Optional[str] = None
    value: Optional[str] = None

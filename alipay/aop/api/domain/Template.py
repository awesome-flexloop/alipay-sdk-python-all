#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Context import Context
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Template(AlipayModel):
    context: Optional[Context] = None
    template_id: Optional[str] = None

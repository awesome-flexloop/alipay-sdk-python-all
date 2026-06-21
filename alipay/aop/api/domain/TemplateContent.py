#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateContent(AlipayModel):
    annotation: Optional[str] = None
    tpl_code: Optional[str] = None
    tpl_data: Optional[str] = None

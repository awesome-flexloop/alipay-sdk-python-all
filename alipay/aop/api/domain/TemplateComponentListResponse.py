#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ComponentDTO import ComponentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateComponentListResponse(AlipayModel):
    component: Optional[List[ComponentDTO]] = None
    template_code: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FillContent import FillContent
from alipay.aop.api.domain.SignField import SignField
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateInfo(AlipayModel):
    fill_contents: Optional[List[FillContent]] = None
    name: Optional[str] = None
    signfields: Optional[SignField] = None
    template_id: Optional[str] = None

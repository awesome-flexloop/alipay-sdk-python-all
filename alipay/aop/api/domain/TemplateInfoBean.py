#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FillContent import FillContent
from alipay.aop.api.domain.SignFieldBean import SignFieldBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateInfoBean(AlipayModel):
    fill_contents: Optional[List[FillContent]] = None
    name: Optional[str] = None
    signfields: Optional[List[SignFieldBean]] = None
    template_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplateData import TemplateData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PageContentCardDetail(AlipayModel):
    contents: Optional[List[TemplateData]] = None
    index: Optional[str] = None
    template_id: Optional[str] = None

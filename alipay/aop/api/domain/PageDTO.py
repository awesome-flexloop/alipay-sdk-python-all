#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplateVersionDTO import TemplateVersionDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PageDTO(AlipayModel):
    data: Optional[List[TemplateVersionDTO]] = None
    page: Optional[str] = None
    size: Optional[str] = None
    total: Optional[str] = None

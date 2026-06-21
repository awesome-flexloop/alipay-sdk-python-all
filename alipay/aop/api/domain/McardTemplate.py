#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateStyleInfoDTO import TemplateStyleInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class McardTemplate(AlipayModel):
    card_type: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    template_id: Optional[str] = None
    template_style_info: Optional[TemplateStyleInfoDTO] = None

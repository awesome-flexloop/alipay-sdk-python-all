#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgmTagDTO import AgmTagDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateInstacneDTO(AlipayModel):
    file_name: Optional[str] = None
    html_oss_url: Optional[str] = None
    html_preview_url: Optional[str] = None
    inst_id: Optional[str] = None
    oss_url: Optional[str] = None
    preview_url: Optional[str] = None
    tags: Optional[List[AgmTagDTO]] = None
    template_code: Optional[str] = None

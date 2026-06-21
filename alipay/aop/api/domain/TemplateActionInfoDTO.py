#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateActionMiniAppUrlDTO import TemplateActionMiniAppUrlDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateActionInfoDTO(AlipayModel):
    code: Optional[str] = None
    mini_app_url: Optional[TemplateActionMiniAppUrlDTO] = None
    text: Optional[str] = None
    url: Optional[str] = None
    url_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplatePreviewResponse(AlipayModel):
    preview_url: Optional[str] = None
    template_code: Optional[str] = None
    template_name: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgmTemplateInstanceDTO(AlipayModel):
    file_name: Optional[str] = None
    html_oss_url: Optional[str] = None
    html_preview_url: Optional[str] = None
    inst_id: Optional[str] = None
    oss_url: Optional[str] = None
    preview_url: Optional[str] = None
    template_code: Optional[str] = None

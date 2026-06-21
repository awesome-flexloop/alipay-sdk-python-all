#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateDTO(AlipayModel):
    description: Optional[str] = None
    file_name: Optional[str] = None
    file_url: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    html_file_url: Optional[str] = None
    id: Optional[str] = None
    status: Optional[str] = None
    template_code: Optional[str] = None
    template_name: Optional[str] = None
    version_no: Optional[str] = None

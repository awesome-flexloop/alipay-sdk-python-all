#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiMatterAttachmentDTO(AlipayModel):
    attachment_code: Optional[str] = None
    attachment_name: Optional[str] = None
    attachment_path: Optional[str] = None
    attachment_url: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    matter_code: Optional[str] = None

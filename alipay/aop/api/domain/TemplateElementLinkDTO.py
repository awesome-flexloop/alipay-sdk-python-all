#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateElementLinkDTO(AlipayModel):
    content: Optional[str] = None
    creator_name: Optional[str] = None
    creator_no: Optional[str] = None
    element_code: Optional[str] = None
    name: Optional[str] = None
    sort_value: Optional[str] = None
    template_code: Optional[str] = None
    template_version: Optional[str] = None
    tenant: Optional[str] = None
    type: Optional[str] = None
    uk: Optional[str] = None

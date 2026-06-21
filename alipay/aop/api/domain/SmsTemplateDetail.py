#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SmsTemplateDetail(AlipayModel):
    audit_status: Optional[str] = None
    create_date: Optional[str] = None
    reason: Optional[str] = None
    template_code: Optional[str] = None
    template_content: Optional[str] = None
    template_name: Optional[str] = None
    template_type: Optional[str] = None

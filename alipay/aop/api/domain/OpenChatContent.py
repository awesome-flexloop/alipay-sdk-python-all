#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateContent import TemplateContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenChatContent(AlipayModel):
    pack_no: Optional[str] = None
    step: Optional[str] = None
    template: Optional[TemplateContent] = None
    text: Optional[str] = None
    time: Optional[str] = None
    title: Optional[str] = None
    tpl_code: Optional[str] = None
    tpl_data: Optional[str] = None
    type: Optional[str] = None

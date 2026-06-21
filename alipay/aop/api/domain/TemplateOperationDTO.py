#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplateTextMessageDTO import TemplateTextMessageDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateOperationDTO(AlipayModel):
    alt_text: Optional[str] = None
    format_type: Optional[str] = None
    message: Optional[str] = None
    message_encoding: Optional[str] = None
    text_messages: Optional[List[TemplateTextMessageDTO]] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateDataDTO import TemplateDataDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatContentDTO(AlipayModel):
    index: Optional[str] = None
    template_data: Optional[TemplateDataDTO] = None
    template_id: Optional[str] = None
    template_type: Optional[str] = None

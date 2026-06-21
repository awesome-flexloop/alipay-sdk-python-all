#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateDataDTO import TemplateDataDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardUnit(AlipayModel):
    template_code: Optional[str] = None
    template_data: Optional[TemplateDataDTO] = None

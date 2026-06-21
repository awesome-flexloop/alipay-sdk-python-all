#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplatePlaceholderDTO import TemplatePlaceholderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseNotifySendModel(AlipayModel):
    passport_id: Optional[str] = None
    scene: Optional[str] = None
    template_placeholder_list: Optional[List[TemplatePlaceholderDTO]] = None

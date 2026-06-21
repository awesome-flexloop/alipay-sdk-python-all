#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateEInfoMoreDTO import TemplateEInfoMoreDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateEInfoUnitDTO(AlipayModel):
    icon: Optional[str] = None
    key: Optional[str] = None
    label: Optional[str] = None
    more: Optional[TemplateEInfoMoreDTO] = None
    type: Optional[str] = None
    value: Optional[str] = None

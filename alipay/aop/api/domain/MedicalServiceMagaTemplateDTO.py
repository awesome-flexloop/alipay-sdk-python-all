#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalServiceMagaCardDTO import MedicalServiceMagaCardDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalServiceMagaTemplateDTO(AlipayModel):
    card_count: Optional[str] = None
    card_list: Optional[List[MedicalServiceMagaCardDTO]] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None

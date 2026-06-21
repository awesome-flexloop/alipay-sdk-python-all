#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplateRightsContentDTO import TemplateRightsContentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateOpenCardConfDTO(AlipayModel):
    card_rights: Optional[List[TemplateRightsContentDTO]] = None
    conf: Optional[str] = None
    open_card_source_type: Optional[str] = None
    open_card_url: Optional[str] = None
    source_app_id: Optional[str] = None

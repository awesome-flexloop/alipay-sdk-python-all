#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiPartnerSaDTO(AlipayModel):
    keyword_index: Optional[str] = None
    ou_code: Optional[str] = None
    ou_id: Optional[str] = None
    partner_name: Optional[str] = None

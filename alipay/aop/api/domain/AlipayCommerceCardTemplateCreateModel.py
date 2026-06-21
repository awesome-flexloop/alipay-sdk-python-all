#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardTemplateInfo import CardTemplateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCardTemplateCreateModel(AlipayModel):
    card_template_info: Optional[CardTemplateInfo] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateFormFields import TemplateFormFields
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateFormConfig(AlipayModel):
    fields: Optional[TemplateFormFields] = None
    open_card_mini_app_id: Optional[str] = None

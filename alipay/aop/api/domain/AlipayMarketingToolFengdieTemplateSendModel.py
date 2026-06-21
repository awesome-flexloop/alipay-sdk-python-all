#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolFengdieTemplateSendModel(AlipayModel):
    operator: Optional[str] = None
    space_ids: Optional[str] = None
    template_name: Optional[str] = None

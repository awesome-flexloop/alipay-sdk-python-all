#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateCardLevelConfDTO(AlipayModel):
    level: Optional[str] = None
    level_desc: Optional[str] = None
    level_icon: Optional[str] = None
    level_show_name: Optional[str] = None

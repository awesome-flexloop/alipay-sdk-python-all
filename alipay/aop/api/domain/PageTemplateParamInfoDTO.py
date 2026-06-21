#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PageTemplateParamInfoDTO(AlipayModel):
    allow_user_input: Optional[str] = None
    code: Optional[str] = None
    ext_info: Optional[str] = None
    front_render_type: Optional[str] = None
    label: Optional[str] = None
    required: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None

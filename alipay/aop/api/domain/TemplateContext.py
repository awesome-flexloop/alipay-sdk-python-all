#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateKeyword import TemplateKeyword
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateContext(AlipayModel):
    action_name: Optional[str] = None
    biz_data: Optional[str] = None
    first: Optional[TemplateKeyword] = None
    head_color: Optional[str] = None
    remark: Optional[TemplateKeyword] = None
    url: Optional[str] = None

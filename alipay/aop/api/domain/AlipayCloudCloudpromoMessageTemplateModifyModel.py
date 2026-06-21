#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMessageTemplateModifyModel(AlipayModel):
    remark: Optional[str] = None
    sign_name: Optional[str] = None
    template_code: Optional[str] = None
    template_content: Optional[str] = None
    template_name: Optional[str] = None
    template_type: Optional[str] = None

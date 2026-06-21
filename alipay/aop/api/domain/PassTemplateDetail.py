#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PassTemplateDetail(AlipayModel):
    create_time: Optional[str] = None
    modify_time: Optional[str] = None
    tpl_content: Optional[str] = None
    tpl_id: Optional[str] = None
    tpl_params: Optional[str] = None

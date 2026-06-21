#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateActionMiniAppUrlDTO(AlipayModel):
    display_on_list: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_page_param: Optional[str] = None
    mini_query_param: Optional[str] = None

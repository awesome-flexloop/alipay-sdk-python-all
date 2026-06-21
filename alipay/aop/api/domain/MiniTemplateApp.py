#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniTemplateVersionInfo import MiniTemplateVersionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniTemplateApp(AlipayModel):
    app_name: Optional[str] = None
    date_create: Optional[str] = None
    logo_url: Optional[str] = None
    mini_app_id: Optional[str] = None
    version_list: Optional[List[MiniTemplateVersionInfo]] = None

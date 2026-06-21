#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppTemplateData(AlipayModel):
    app_name: Optional[str] = None
    desc: Optional[str] = None
    image: Optional[str] = None
    link: Optional[str] = None
    logo: Optional[str] = None
    title: Optional[str] = None

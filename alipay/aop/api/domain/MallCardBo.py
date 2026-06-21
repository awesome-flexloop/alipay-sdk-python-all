#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallCardBo(AlipayModel):
    benefit_desc: Optional[str] = None
    card_logo_url: Optional[str] = None
    ext_info: Optional[str] = None
    level_show_name: Optional[str] = None
    template_id: Optional[str] = None
    title: Optional[str] = None

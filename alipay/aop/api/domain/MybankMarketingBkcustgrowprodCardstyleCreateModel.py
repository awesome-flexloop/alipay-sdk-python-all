#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankMarketingBkcustgrowprodCardstyleCreateModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    link_resource: Optional[str] = None
    need_link: Optional[str] = None
    open_id: Optional[str] = None
    selected: Optional[str] = None
    source: Optional[str] = None
    style_origin_id: Optional[str] = None
    style_resource: Optional[str] = None
    template_id: Optional[str] = None

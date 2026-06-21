#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MiniAppPageBizAttrContent import MiniAppPageBizAttrContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcMiniappPageurlQueryModel(AlipayModel):
    biz_data: Optional[MiniAppPageBizAttrContent] = None
    enterprise_id: Optional[str] = None
    page_id: Optional[str] = None
    page_type: Optional[str] = None

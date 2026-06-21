#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayWidgetCardTplItemSimplifyInfo import AlipayWidgetCardTplItemSimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayWidgetCardTplItemInfo(AlipayModel):
    content: Optional[str] = None
    content_fill_mode: Optional[str] = None
    key: Optional[str] = None
    key_list: Optional[List[AlipayWidgetCardTplItemSimplifyInfo]] = None
    limit_size: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
    url_fill_mode: Optional[str] = None

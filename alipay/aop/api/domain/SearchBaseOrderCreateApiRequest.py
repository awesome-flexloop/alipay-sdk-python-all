#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SearchBaseItems import SearchBaseItems
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBaseOrderCreateApiRequest(AlipayModel):
    access_type: Optional[str] = None
    appid: Optional[str] = None
    base_items: Optional[SearchBaseItems] = None
    descprise: Optional[str] = None
    is_draft: Optional[str] = None
    order_id: Optional[str] = None
    spec_code: Optional[str] = None

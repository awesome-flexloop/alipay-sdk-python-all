#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOrderDetailDataBaseItems(AlipayModel):
    can_search: Optional[str] = None
    desc: Optional[str] = None
    img: Optional[str] = None
    key_word: Optional[str] = None
    name: Optional[str] = None
    region: Optional[str] = None
    serv_can_search: Optional[str] = None
    serv_search_keywords: Optional[str] = None
    template_id: Optional[str] = None
    url: Optional[str] = None

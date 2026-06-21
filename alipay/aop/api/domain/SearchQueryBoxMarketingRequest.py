#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchQueryBoxMarketingRequest(AlipayModel):
    brand_id: Optional[str] = None
    fuzzy_matching: Optional[str] = None
    item_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    pid: Optional[str] = None
    query_last_version: Optional[str] = None
    query_serv_info: Optional[str] = None
    status_list: Optional[str] = None

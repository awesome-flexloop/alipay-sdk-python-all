#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SearchBoxKeywordInfo import SearchBoxKeywordInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBoxAreaKeyWordModule(AlipayModel):
    latest_audit_area_keyword_info: Optional[SearchBoxKeywordInfo] = None
    module_id: Optional[str] = None
    module_type: Optional[str] = None
    valid_area_keyword_info: Optional[SearchBoxKeywordInfo] = None

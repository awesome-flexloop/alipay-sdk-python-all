#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchBoxAppInfo import SearchBoxAppInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBoxAccountModule(AlipayModel):
    app_infos: Optional[List[SearchBoxAppInfo]] = None
    module_id: Optional[str] = None
    module_type: Optional[str] = None

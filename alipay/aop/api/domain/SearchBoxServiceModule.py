#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchBoxServiceInfo import SearchBoxServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBoxServiceModule(AlipayModel):
    module_id: Optional[str] = None
    module_type: Optional[str] = None
    service_infos: Optional[List[SearchBoxServiceInfo]] = None

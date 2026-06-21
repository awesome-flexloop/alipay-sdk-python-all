#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniAppVersionQueryInfo import MiniAppVersionQueryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionBatchqueryModel(AlipayModel):
    bundle_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    version_list: Optional[List[MiniAppVersionQueryInfo]] = None

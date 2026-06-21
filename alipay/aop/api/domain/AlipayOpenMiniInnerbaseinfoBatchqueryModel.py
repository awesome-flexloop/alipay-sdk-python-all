#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniAppBaseInfoQueryInfo import MiniAppBaseInfoQueryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerbaseinfoBatchqueryModel(AlipayModel):
    inst_code: Optional[str] = None
    mini_app_id_list: Optional[List[MiniAppBaseInfoQueryInfo]] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMessageTemplateBatchqueryModel(AlipayModel):
    biz_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    status_list: Optional[str] = None

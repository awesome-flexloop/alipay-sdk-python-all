#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RobbyOpenObjectInfoBatchqueryModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_object_no_list: Optional[str] = None
    object_library_id: Optional[str] = None

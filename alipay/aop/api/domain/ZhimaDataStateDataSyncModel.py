#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaDataStateDataSyncModel(AlipayModel):
    biz_data: Optional[str] = None
    biz_state_code: Optional[str] = None
    category_code: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_principal_id: Optional[str] = None
    service_id: Optional[str] = None
    user_id: Optional[str] = None

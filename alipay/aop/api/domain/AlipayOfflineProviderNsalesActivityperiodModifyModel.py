#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NSalesSubActivityModify import NSalesSubActivityModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNsalesActivityperiodModifyModel(AlipayModel):
    activity_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    period_list: Optional[List[NSalesSubActivityModify]] = None
    reason_code: Optional[str] = None

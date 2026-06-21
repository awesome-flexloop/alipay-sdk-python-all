#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimReportModifyModel(AlipayModel):
    accident_address: Optional[str] = None
    accident_desc: Optional[str] = None
    accident_time: Optional[str] = None
    biz_data: Optional[str] = None
    claim_report_no: Optional[str] = None

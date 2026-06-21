#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodBillQueryModel(AlipayModel):
    app_seqno: Optional[str] = None
    drawdown_no: Optional[str] = None
    ext_param: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None

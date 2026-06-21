#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityGoods import ActivityGoods
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossCommMsgtoCeBindModel(AlipayModel):
    business_scope: Optional[str] = None
    cert_no: Optional[ActivityGoods] = None
    hascode: Optional[str] = None
    mobile: Optional[str] = None
    province_code: Optional[str] = None
    user_name: Optional[str] = None

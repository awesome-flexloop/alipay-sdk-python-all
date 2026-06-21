#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FinEquityInfo import FinEquityInfo
from alipay.aop.api.domain.FinUserInfo import FinUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneMarketingEquitystatusThirdpartModifyModel(AlipayModel):
    equity_code: Optional[str] = None
    equity_info: Optional[FinEquityInfo] = None
    out_biz_no: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    update_time: Optional[str] = None
    user_info: Optional[FinUserInfo] = None
